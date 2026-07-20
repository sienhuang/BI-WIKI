"""Generate the page-bound Qwen3 narration for the rebuilt BI-WIKI video."""

from pathlib import Path

from mlx_audio.tts.generate import generate_audio
from mlx_audio.tts.utils import load_model


MODEL = "mlx-community/Qwen3-TTS-12Hz-1.7B-VoiceDesign-8bit"
OUTPUT = Path(__file__).resolve().parents[1] / "out/qwen3-rebuild-audio"
STYLE = (
    "请使用自然、清晰、可信的普通话女声，以冷静的产品叙事方式讲述。"
    "语速自然，句间轻微换气，不要播音腔、夸张或刻意强调英文缩写。"
)
SCENES = [
    "面对一个业务问题，BI-WIKI 不从猜测开始。",
    "它先把散落的表、指标和业务术语，整理成可检索、可追溯的语义上下文。",
    "提问之后，混合检索锁定正确的表、指标和口径，图谱与血缘补足它们之间的关系。",
    "分析 Agent 只在已接地的上下文中生成 SQL，并先通过只读、白名单和限额校验。",
    "通过校验后，OneSQL 在真实数仓执行。答案附带结果、查询编号与使用的口径。",
    "如果查询失败、空结果或语义不足，评测会把问题带回复盘和优化，补齐后重新运行。",
    "从知识到语义，再到行动和证据。BI-WIKI，让数据分析成为一条可验证、可持续进化的链路。",
]


def main() -> None:
    OUTPUT.mkdir(parents=True, exist_ok=True)
    model = load_model(MODEL)
    for index, text in enumerate(SCENES, start=1):
        generate_audio(
            text=text,
            model=model,
            instruct=STYLE,
            lang_code="zh",
            speed=1.04,
            temperature=0.5,
            output_path=str(OUTPUT),
            file_prefix=f"scene-{index}",
            audio_format="wav",
            verbose=True,
        )


if __name__ == "__main__":
    main()
