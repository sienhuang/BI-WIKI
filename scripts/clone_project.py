"""把一个项目的全部数据克隆成一个全新项目(同库同存储同 Milvus)。

复制内容:project 行 + pages + page_revisions(完整历史)+ edges(知识图谱)
+ sources(含对象存储 blob 物理复制)+ Milvus 向量(直接复制,不重嵌入)。

设计:底层直拷,不走 repo 的 upsert(避免 bump 版本/触发副作用),逐行忠实复制;
所有 id 重新生成,old→new 映射用于改写 edges.from_id/to_id、revisions.page_id、向量主键。

用法(项目根、激活 venv 后):
    python scripts/clone_project.py --source bi-wiki-v3 --target bi-wiki-v4
    python scripts/clone_project.py --source bi-wiki-v3 --target bi-wiki-v4 --dry-run
    python scripts/clone_project.py --source <project-uuid> --target bi-wiki-v4 --no-vectors

--source 可传项目名或 UUID;同名多个项目会报错,改用 UUID。
"""

from __future__ import annotations

import argparse
import asyncio
import os
from datetime import datetime, timezone
from uuid import uuid4

from sqlalchemy import delete, insert, select

from app.config import get_settings
from app.infra.db.base import make_engine, make_session_factory
from app.infra.db.orm import EdgeORM, PageORM, PageRevisionORM, ProjectORM, SourceORM
from app.infra.storage.factory import get_object_store

_VEC_FIELDS = ["id", "project_id", "page_id", "chunk_index", "heading", "text", "weight", "vector"]


def _now() -> datetime:
    return datetime.now(timezone.utc)


async def _bulk(session, orm_cls, rows: list[dict], batch: int = 1000) -> None:
    """分批 Core bulk insert(每批 batch 行,避开 asyncpg 32767 参数上限)。"""
    for i in range(0, len(rows), batch):
        await session.execute(insert(orm_cls), rows[i : i + batch])


async def _resolve_source(session, source: str) -> ProjectORM:
    """按 UUID 或名字定位源项目;同名多个则报错。"""
    row = (await session.execute(select(ProjectORM).where(ProjectORM.id == source))).scalar_one_or_none()
    if row is not None:
        return row
    rows = (await session.execute(select(ProjectORM).where(ProjectORM.name == source))).scalars().all()
    if not rows:
        raise SystemExit(f"找不到源项目:{source!r}(既不是 id 也不是名字)")
    if len(rows) > 1:
        ids = ", ".join(r.id for r in rows)
        raise SystemExit(f"有 {len(rows)} 个项目都叫 {source!r},请改用 UUID:{ids}")
    return rows[0]


async def _clone_sql(session, src: ProjectORM, target: str, dry_run: bool):
    """复制 project/pages/revisions/edges/sources 的 DB 行。返回 (new_pid, id_map, sources_to_copy)。"""
    new_pid = str(uuid4())

    pages = (await session.execute(select(PageORM).where(PageORM.project_id == src.id))).scalars().all()
    edges = (await session.execute(select(EdgeORM).where(EdgeORM.project_id == src.id))).scalars().all()
    sources = (await session.execute(select(SourceORM).where(SourceORM.project_id == src.id))).scalars().all()

    id_map: dict[str, str] = {p.id: str(uuid4()) for p in pages}

    # revisions 按 page_id 分批拉(IN 列表过长会超 asyncpg 32767 参数上限)
    old_page_ids = list(id_map)
    revs = []
    for i in range(0, len(old_page_ids), 500):
        chunk = old_page_ids[i : i + 500]
        revs.extend(
            (await session.execute(select(PageRevisionORM).where(PageRevisionORM.page_id.in_(chunk))))
            .scalars().all()
        )

    print(f"源项目 {src.name!r}({src.id}) → 新项目 {target!r}({new_pid})")
    print(f"  pages={len(pages)}  revisions={len(revs)}  edges={len(edges)}  sources={len(sources)}")

    if dry_run:
        return new_pid, id_map, [], pages

    # 1) project 行
    session.add(
        ProjectORM(
            id=new_pid, name=target, schema_md=src.schema_md, purpose_md=src.purpose_md,
            owner_uid=src.owner_uid, auto_ingest=src.auto_ingest, scan_prefix=src.scan_prefix,
            scan_interval_min=src.scan_interval_min, created_at=_now(),
        )
    )
    await session.flush()
    # 2) pages(逐字段复制,新 id/新 project_id,其余保持) —— 分批 Core bulk insert(数万行)
    await _bulk(session, PageORM, [
        {"id": id_map[p.id], "project_id": new_pid, "slug": p.slug, "type": p.type, "title": p.title,
         "body": p.body, "frontmatter": p.frontmatter, "weight": p.weight, "content_hash": p.content_hash,
         "version": p.version, "created_at": p.created_at, "updated_at": p.updated_at, "deleted_at": p.deleted_at}
        for p in pages
    ])
    # 3) page_revisions(完整历史;page_id 改写到新页)
    await _bulk(session, PageRevisionORM, [
        {"id": str(uuid4()), "page_id": id_map[r.page_id], "version": r.version, "title": r.title,
         "body": r.body, "frontmatter": r.frontmatter, "editor": r.editor, "reason": r.reason,
         "created_at": r.created_at}
        for r in revs
    ])
    # 4) edges(改写 from_id/to_id 到新页;to_id 可能为空 → 悬挂链接照搬)
    await _bulk(session, EdgeORM, [
        {"project_id": new_pid, "from_id": id_map[e.from_id], "to_slug": e.to_slug,
         "to_id": id_map.get(e.to_id) if e.to_id else None}
        for e in edges
    ])
    # sources 的 DB 行在 blob 复制成功后再插(见 _copy_sources),这里把待办带出去
    return new_pid, id_map, sources, pages


async def _copy_sources(session, settings, new_pid: str, sources) -> int:
    """物理复制对象存储 blob 到新 project 前缀,再插 source 行。返回成功数。"""
    store = get_object_store(settings)
    ok = 0
    for s in sources:
        base = os.path.basename(s.object_key or s.filename)
        new_key = f"{new_pid}/{s.hash}/{base}"
        try:
            data = await store.get(s.object_key)
        except Exception as e:  # noqa: BLE001
            print(f"  ⚠ 跳过 source {s.filename!r}:读 blob 失败({s.object_key}):{e}")
            continue
        await store.put(new_key, data)
        session.add(
            SourceORM(
                id=str(uuid4()), project_id=new_pid, filename=s.filename, object_key=new_key,
                hash=s.hash, size_bytes=s.size_bytes, scan_key=s.scan_key,
                created_at=s.created_at, ingested_at=s.ingested_at,
            )
        )
        ok += 1
    return ok


def _copy_vectors(settings, src_pid: str, new_pid: str, id_map: dict[str, str]) -> int:
    """直接复制 Milvus 向量(不重嵌入)。改写 project_id/page_id 与主键 id=<new_page>#<idx>。"""
    from pymilvus import MilvusClient

    client = MilvusClient(uri=settings.milvus_uri)
    # 集合名 = {milvus_collection}_{dim}_w1(dim 由部署决定);列出候选,挑含源项目数据的那个
    cands = [
        c for c in client.list_collections()
        if c.startswith(settings.milvus_collection) and c.endswith("_w1")
    ]
    coll = None
    for c in cands:
        n = client.query(c, filter=f'project_id == "{src_pid}"', output_fields=["id"], limit=1)
        if n:
            coll = c
            break
    if coll is None:
        print(f"  ⚠ 未找到含源项目向量的集合(候选:{cands});跳过向量复制")
        return 0
    print(f"  向量集合:{coll}")

    total = 0
    expr = f'project_id == "{src_pid}"'

    def _remap(batch):
        rows = []
        for r in batch:
            old_pg = r["page_id"]
            new_pg = id_map.get(old_pg)
            if new_pg is None:    # 该页不在本次克隆范围(理论上不会)
                continue
            rows.append({
                "id": f'{new_pg}#{r["chunk_index"]}', "project_id": new_pid, "page_id": new_pg,
                "chunk_index": r["chunk_index"], "heading": r["heading"], "text": r["text"],
                "weight": r.get("weight", 1.0), "vector": r["vector"],
            })
        return rows

    try:
        it = client.query_iterator(collection_name=coll, filter=expr, output_fields=_VEC_FIELDS, batch_size=500)
        while True:
            batch = it.next()
            if not batch:
                break
            rows = _remap(batch)
            if rows:
                client.insert(coll, data=rows)
                total += len(rows)
        it.close()
    except AttributeError:
        # 老版本 pymilvus 无 query_iterator:一次拉(注意 Milvus 默认上限)
        batch = client.query(coll, filter=expr, output_fields=_VEC_FIELDS, limit=16384)
        if len(batch) == 16384:
            print("  ⚠ 向量数达到单次查询上限 16384,可能未取全;建议升级 pymilvus 走 iterator")
        rows = _remap(batch)
        if rows:
            client.insert(coll, data=rows)
        total += len(rows)
    return total


async def _delete_blobs(settings, pid: str) -> int:
    """删该项目前缀下的全部对象存储 blob(两种后端各自处理)。"""
    store = get_object_store(settings)
    objs = await store.list_objects(f"{pid}/")
    n = 0
    for o in objs:
        if hasattr(store, "_bucket"):        # S3ObjectStore
            await asyncio.to_thread(store._client.delete_object, Bucket=store._bucket, Key=o.key)
        else:                                # LocalObjectStore
            await asyncio.to_thread(lambda k=o.key: os.remove(store._resolve(k)))
        n += 1
    return n


def _delete_vectors(settings, pid: str) -> int:
    """删该项目在 Milvus 各候选集合里的全部向量。"""
    from pymilvus import MilvusClient

    client = MilvusClient(uri=settings.milvus_uri)
    cands = [c for c in client.list_collections()
             if c.startswith(settings.milvus_collection) and c.endswith("_w1")]
    total = 0
    for c in cands:
        before = client.query(c, filter=f'project_id == "{pid}"', output_fields=["id"], limit=1)
        if not before:
            continue
        client.delete(c, filter=f'project_id == "{pid}"')
        total += 1   # 集合数(具体条数 Milvus delete 不直接返回)
    return total


async def _delete_project(session, settings, proj: ProjectORM, dry_run: bool, keep_project: bool = False) -> None:
    """清理一个项目的数据:SQL 行(edges/revisions 无外键需显式删)+ Milvus 向量 + 存储 blob。

    keep_project=True:保留项目行与 id(只清空内容,前端不用重选);False:连项目行一起删。
    """
    pid = proj.id
    page_ids = (await session.execute(select(PageORM.id).where(PageORM.project_id == pid))).scalars().all()
    n_rev = 0
    for i in range(0, len(page_ids), 500):
        n_rev += len((await session.execute(
            select(PageRevisionORM.id).where(PageRevisionORM.page_id.in_(page_ids[i : i + 500]))
        )).scalars().all())
    n_edge = len((await session.execute(select(EdgeORM.from_id).where(EdgeORM.project_id == pid))).scalars().all())
    n_src = len((await session.execute(select(SourceORM.id).where(SourceORM.project_id == pid))).scalars().all())
    mode = "清空数据(保留项目)" if keep_project else "全量删除(连项目)"
    print(f"将{mode} {proj.name!r}({pid}):pages={len(page_ids)} revisions={n_rev} "
          f"edges={n_edge} sources={n_src}")
    if dry_run:
        print("（dry-run，未删除）")
        return

    # 1) SQL:revisions(按 page_id 分批)→ edges → pages → sources →(可选)project
    for i in range(0, len(page_ids), 500):
        await session.execute(delete(PageRevisionORM).where(PageRevisionORM.page_id.in_(page_ids[i : i + 500])))
    await session.execute(delete(EdgeORM).where(EdgeORM.project_id == pid))
    await session.execute(delete(PageORM).where(PageORM.project_id == pid))
    await session.execute(delete(SourceORM).where(SourceORM.project_id == pid))
    if not keep_project:
        await session.execute(delete(ProjectORM).where(ProjectORM.id == pid))
    await session.commit()
    print("  ✅ SQL 已删除" + ("(项目行保留)" if keep_project else ""))

    n_blob = await _delete_blobs(settings, pid)
    print(f"  ✅ 存储 blob 已删除:{n_blob} 个")
    n_vec = await asyncio.to_thread(_delete_vectors, settings, pid)
    print(f"  ✅ Milvus 向量已清理:{n_vec} 个集合")
    print(f"\n已{mode}:{proj.name!r}")


async def main() -> None:
    ap = argparse.ArgumentParser(description="克隆一个项目的全部数据到全新项目")
    ap.add_argument("--source", default="bi-wiki-v3", help="源项目名或 UUID")
    ap.add_argument("--target", default="bi-wiki-v4", help="新项目名")
    ap.add_argument("--no-vectors", action="store_true", help="不复制 Milvus 向量")
    ap.add_argument("--dry-run", action="store_true", help="只统计不写入/不删除")
    ap.add_argument("--delete", metavar="NAME_OR_ID", default=None,
                    help="全量删除某项目(连项目行:SQL + Milvus 向量 + 存储 blob)后退出,不做克隆")
    ap.add_argument("--clear", metavar="NAME_OR_ID", default=None,
                    help="清空某项目数据但保留项目行与 id(前端不用重选)后退出,不做克隆")
    args = ap.parse_args()

    settings = get_settings()
    engine = make_engine(settings.database_url)
    session_factory = make_session_factory(engine)

    try:
        async with session_factory() as session:
            # 清理模式:删/清空指定项目后退出
            if args.delete or args.clear:
                target = args.delete or args.clear
                proj = await _resolve_source(session, target)
                await _delete_project(session, settings, proj, args.dry_run, keep_project=bool(args.clear))
                return

            src = await _resolve_source(session, args.source)
            dup = (await session.execute(select(ProjectORM).where(ProjectORM.name == args.target))).scalars().all()
            if dup and not args.dry_run:
                ids = ", ".join(d.id for d in dup)
                raise SystemExit(f"已存在名为 {args.target!r} 的项目({ids});换个名字或先删除")

            # 上面的查询已隐式开启事务;这里不再用 session.begin(),改为最后显式 commit。
            new_pid, id_map, sources, _pages = await _clone_sql(session, src, args.target, args.dry_run)
            if args.dry_run:
                print("（dry-run，未写入）")
                return
            n_src = await _copy_sources(session, settings, new_pid, sources)
            await session.commit()   # SQL 原子提交(失败则全回滚,什么都不留)
            # 向量在事务外复制(Milvus 非事务)。
            print(f"  ✅ SQL 已提交:project + {len(id_map)} pages + edges + revisions + {n_src} sources")

            n_vec = 0
            if not args.no_vectors:
                n_vec = await asyncio.to_thread(_copy_vectors, settings, src.id, new_pid, id_map)
            print(f"  ✅ 向量复制:{n_vec} 条")
            print(f"\n完成。新项目 {args.target!r} id={new_pid}")
    finally:
        await engine.dispose()


if __name__ == "__main__":
    asyncio.run(main())
