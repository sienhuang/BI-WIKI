"""Generate the complete BI-WIKI narration in one Qwen VoiceDesign pass.

VoiceDesign selects an identity per generation call.  Keeping all eight pages in
one call therefore preserves one voice across the full narration; paragraph
breaks are deliberately retained as page-boundary pauses.
"""

from pathlib import Path

from mlx_audio.tts.generate import generate_audio
from mlx_audio.tts.utils import load_model


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "out" / "qwen3-rich-single-voice-audio"
MODEL = "mlx-community/Qwen3-TTS-12Hz-1.7B-VoiceDesign-8bit"
STYLE = "请使用自然、清晰、温和且可信的普通话女声，以从容的产品叙事方式讲述。段落之间请稍作停顿。"

PAGES = [
    "第一部分。BI-WIKI，让 BI 知识真正能够执行。它连接自进化语义层与可执行的数据分析 Agent。",
    "第二部分。企业并不缺数据。真正的瓶颈，是表结构、指标口径、业务术语和查询经验彼此割裂，答案因此遥远。",
    "第三部分。BI-WIKI 持续采集数据源、文档与数据结构，构建实体、指标和术语，再关联图谱、血缘与业务口径，形成可执行的语义上下文。",
    "第四部分。面对自然语言问题，混合检索结合关键词、向量、图谱和血缘，找到正确的表、指标与上下文，为后续分析接地。",
    "第五部分。分析 Agent 根据问题选择合适的 Skill，在已接地的语义中生成并校验 SQL，再通过 OneSQL 连接真实数仓执行，并返回结果与查询编号。",
    "第六部分。评测不只是一个分数。失败会进入 Review 和 Refine，补全语义后重新运行，让每一次问题都推动系统持续进化。",
    "第七部分。执行全程受到只读、白名单、查询条数、超时和执行闸门保护，并通过 Query ID 与 OpenTelemetry 保留可审计的轨迹。",
    "第八部分。从知识，到语义，到行动与证据。BI-WIKI，是面向数据分析智能的语义底座。",
]


def main() -> None:
    OUTPUT.mkdir(parents=True, exist_ok=True)
    model = load_model(MODEL)
    generate_audio(
        text="\n\n".join(PAGES),
        model=model,
        max_tokens=2400,
        instruct=STYLE,
        lang_code="zh",
        speed=1.04,
        temperature=0.35,
        output_path=str(OUTPUT),
        file_prefix="bi-wiki-single-voice-complete",
        audio_format="wav",
        verbose=True,
    )


if __name__ == "__main__":
    main()
