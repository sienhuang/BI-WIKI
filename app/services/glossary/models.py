"""glossary 挖掘的领域模型(纯 Pydantic)。"""

from __future__ import annotations

from pydantic import BaseModel, Field


class GlossaryCandidate(BaseModel):
    """一个候选 glossary 词条:业务名 → 别名/展开/说明,附举证。

    term/aliases/expansions/note 由 LLM 结构化产出;freq/user_count/example_questions
    是客户端挖掘阶段的举证(写进 review.description,供人工审批时判断)。
    """

    term: str                                     # 业务名/中文名,如「无尽对决」
    aliases: list[str] = Field(default_factory=list)      # 同义/简称:决胜巅峰、ML
    expansions: list[str] = Field(default_factory=list)   # 库名/前缀/英文名:ml_ods*、MLBB
    note: str = ""                                # 一句话说明
    freq: int = 0                                 # 命中问题次数(去重后)
    user_count: int = 0                           # 命中的不同用户数
    example_questions: list[str] = Field(default_factory=list)  # 举证问题
