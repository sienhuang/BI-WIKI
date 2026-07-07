"""classify:决定走哪个 recipe,写 ctx.route。

决策 = 规则 + LLM 兜底(决策 #1):
- 规则高置信(>= rule_threshold)→ 直接用规则,免费、确定;
- 规则不决 且 step cfg 开了 `llm_fallback` → 用 LLM 选路,输出约束在已知 recipe 名集合内,
  并按「源签名」缓存(进程内)避免同内容重复烧 token。

默认 `llm_fallback=False` → 永远走规则,行为与今天的 `looks_like_table_json` if/else 完全一致。
要开启:在 recipe 的 classify 步 cfg 里设 `{"use": "classify", "llm_fallback": true, "rule_threshold": 0.8}`。
"""

from __future__ import annotations

import hashlib

from app.services.ingest.context import IngestContext
from app.services.ingest.metric_render import looks_like_chart_index
from app.services.ingest.recipe import DEFAULT_RECIPES
from app.services.ingest.steps.base import step
from app.services.ingest.table_render import looks_like_table_json
from app.services.llm.types import ChatMessage, Role

# 明确「是文档、不该再问 LLM」的扩展名(高置信)
_DOC_EXTS = {"pdf", "docx", "doc", "pptx", "ppt", "xlsx", "xls", "html", "htm"}
# LLM 输出约束在此集合内(已知内置 recipe 名)
_VALID_ROUTES = set(DEFAULT_RECIPES)
# 源签名 → route 缓存(进程内;同内容再次 ingest 不重复问 LLM)
_LLM_CACHE: dict[str, str] = {}


def _ext(filename: str) -> str:
    name = filename or ""
    return name.lower().rsplit(".", 1)[-1] if "." in name else ""


def _rule_classify(text: str, filename: str) -> tuple[str, float]:
    """规则分类,返回 (route, confidence∈[0,1])。"""
    if looks_like_chart_index(text or ""):
        return "chart-json", 1.0          # chart-index 指标定义 JSON:确定(比表 JSON 更具体,先判)
    if looks_like_table_json(text or ""):
        return "table-json", 1.0          # 结构化表 JSON:确定
    if _ext(filename) in _DOC_EXTS:
        return "document", 0.9            # 明确的文档类型:确定走 document
    return "document", 0.5                # md/txt/非表 json 等:不确定,可交给 LLM


def _sig(text: str, filename: str) -> str:
    payload = ((text or "")[:4000] + "|" + (filename or "")).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


async def _llm_classify(ctx: IngestContext, fallback_route: str) -> str:
    """LLM 选路;classify prompt 走注册表(DB 可调),输出约束在已知 recipe 名内,异常即回退。"""
    choices = sorted(_VALID_ROUTES)
    sys_prompt = await ctx.render_prompt("classify", {"choices": ", ".join(choices)})
    sample = (ctx.text or "")[:4000]
    user_prompt = await ctx.render_prompt(
        "classify_user",
        {"choices": ", ".join(choices), "source_filename": ctx.source.filename, "sample": sample},
    )
    try:
        out = await ctx.svc.llm_complete(
            ctx.svc.llm_config,
            [
                ChatMessage(role=Role.system, content=sys_prompt),
                ChatMessage(role=Role.user, content=user_prompt),
            ],
        )
    except Exception:  # noqa: BLE001 - 分类失败不应中断 ingest,回退规则结果
        return fallback_route
    ans = (out or "").strip().splitlines()[0].strip() if out else ""
    for r in choices:
        if r == ans or r in ans:   # 容忍模型多输出一点(模糊匹配已知名)
            return r
    return fallback_route


@step("classify")
async def classify(ctx: IngestContext, cfg: dict) -> None:
    route, conf = _rule_classify(ctx.text or "", ctx.source.filename)
    threshold = cfg.get("rule_threshold", 0.8)
    if conf >= threshold or not cfg.get("llm_fallback", False):
        ctx.route = route
        return
    # 规则不决 + 开了 LLM 兜底:按源签名缓存
    key = _sig(ctx.text or "", ctx.source.filename)
    cached = _LLM_CACHE.get(key)
    if cached is not None:
        ctx.route = cached
        return
    chosen = await _llm_classify(ctx, route)
    _LLM_CACHE[key] = chosen
    ctx.route = chosen
