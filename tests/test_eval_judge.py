"""LLM 裁判:打分解析、夹取、容错(纯函数,fake llm)。"""

from __future__ import annotations

from app.services.eval.judge import judge_answer
from app.services.llm.types import LLMConfig


def fake_llm(reply: str):
    async def _call(config, messages):
        return reply
    return _call


async def test_judge_parses_score():
    score, reason = await judge_answer(
        fake_llm('{"score": 90, "reason": "准确"}'), LLMConfig(),
        question="q", answer="a", reference="ref",
    )
    assert score == 90.0
    assert reason == "准确"


async def test_judge_clamps_out_of_range():
    score, _ = await judge_answer(fake_llm('{"score": 150}'), LLMConfig(), question="q", answer="a")
    assert score == 100.0
    score2, _ = await judge_answer(fake_llm('{"score": -10}'), LLMConfig(), question="q", answer="a")
    assert score2 == 0.0


async def test_judge_extracts_json_from_noise():
    # 模型偶尔会包前后缀,应能抠出 JSON
    score, reason = await judge_answer(
        fake_llm('打分如下:\n{"score": 73, "reason": "有小遗漏"}\n谢谢'),
        LLMConfig(), question="q", answer="a",
    )
    assert score == 73.0 and "遗漏" in reason


async def test_judge_non_json_is_none():
    score, _ = await judge_answer(fake_llm("无法解析的文字"), LLMConfig(), question="q", answer="a")
    assert score is None


async def test_judge_llm_failure_is_none():
    async def boom(config, messages):
        raise RuntimeError("LLM 挂了")

    score, reason = await judge_answer(boom, LLMConfig(), question="q", answer="a")
    assert score is None
    assert "裁判调用失败" in reason
