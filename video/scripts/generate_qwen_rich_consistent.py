"""Render the rich BI-WIKI narration with a reproducible VoiceDesign identity.

VoiceDesign has no reference-audio mode. Resetting its sampling seed before each
page and using low-temperature decoding prevents every page from selecting a
different speaker identity, while keeping page-sized WAVs for exact video sync.
"""

from pathlib import Path

import mlx.core as mx
from mlx_audio.tts.generate import generate_audio
from mlx_audio.tts.utils import load_model


MODEL = "mlx-community/Qwen3-TTS-12Hz-1.7B-VoiceDesign-8bit"
OUTPUT = Path(__file__).resolve().parents[1] / "out/qwen3-rich-seeded-audio"
STYLE = (
    "自然、清晰、温和且可信的普通话女声；成熟、从容的产品叙事语气，"
    "语速自然，句末轻微收束；不要播音腔、夸张或刻意强调英文缩写。"
)
SCENES = [
    "BI-WIKI，让 BI 知识真正能够执行。它连接自进化语义层与可执行的数据分析 Agent。",
    "企业并不缺数据。真正的瓶颈，是表结构、指标口径、业务术语和查询经验彼此割裂，答案因此遥远。",
    "BI-WIKI 持续采集数据源、文档与数据结构，构建实体、指标和术语，再关联图谱、血缘与业务口径，形成可执行的语义上下文。",
    "面对自然语言问题，混合检索结合关键词、向量、图谱和血缘，找到正确的表、指标与上下文，为后续分析接地。",
    "分析 Agent 根据问题选择合适的 Skill，在已接地的语义中生成并校验 SQL，再通过 OneSQL 连接真实数仓执行，并返回结果与查询编号。",
    "评测不只是一个分数。失败会进入 Review 和 Refine，补全语义后重新运行，让每一次问题都推动系统持续进化。",
    "执行全程受到只读、白名单、查询条数、超时和执行闸门保护，并通过 Query ID 与 OpenTelemetry 保留可审计的轨迹。",
    "从知识，到语义，到行动与证据。BI-WIKI，是面向数据分析智能的语义底座。",
]


def main() -> None:
    OUTPUT.mkdir(parents=True, exist_ok=True)
    model = load_model(MODEL)
    for index, text in enumerate(SCENES, start=1):
        # The identical initial RNG state preserves the designed speaker across
        # independent page renders. The model's normal sampling temperature
        # avoids the non-terminating output observed with greedy-like decoding.
        mx.random.seed(20260717)
        generate_audio(
            text=text,
            model=model,
            instruct=STYLE,
            lang_code="zh",
            speed=1.05,
            temperature=0.5,
            output_path=str(OUTPUT),
            file_prefix=f"seeded-{index:02d}",
            audio_format="wav",
            verbose=True,
        )


if __name__ == "__main__":
    main()
