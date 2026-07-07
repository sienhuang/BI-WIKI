"""加权 RRF:权重改变两路融合排序。"""

from __future__ import annotations

from collections import defaultdict

from app.services.search.hybrid import _rrf


def _fuse(kw: list[str], vec: list[str], kw_w: float, vec_w: float) -> list[str]:
    s: dict[str, float] = defaultdict(float)
    _rrf(kw, s, kw_w)
    _rrf(vec, s, vec_w)
    return [pid for pid, _ in sorted(s.items(), key=lambda kv: kv[1], reverse=True)]


def test_equal_weight_keeps_keyword_lead():
    # kw: A>B,vec: B>A;等权下 A(在 kw 第一)略胜
    assert _fuse(["A", "B"], ["B", "A"], 1.0, 1.0)[0] == "A"


def test_vector_weight_flips_order():
    # 向量权重调高 → B(向量第一)反超
    assert _fuse(["A", "B"], ["B", "A"], 1.0, 3.0)[0] == "B"


def test_keyword_weight_reinforces():
    assert _fuse(["A", "B"], ["B", "A"], 3.0, 1.0)[0] == "A"


def test_zero_weight_drops_a_path():
    # vec_weight=0 → 完全只看关键词路
    s: dict[str, float] = defaultdict(float)
    _rrf(["B", "A"], s, 0.0)  # 这一路不应贡献任何分
    assert s == {}
    assert _fuse(["A"], ["B"], 1.0, 0.0) == ["A"]


def test_both_paths_hit_outranks_single():
    # C 两路都命中(各第二),D 只一路第一;两路加权后 C 应能与 D 竞争
    order = _fuse(["X", "C"], ["D", "C"], 1.0, 1.0)
    assert "C" in order and order.index("C") <= order.index("X")
