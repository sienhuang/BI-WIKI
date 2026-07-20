"""BI Agent 运行时 Skill 契约。Skill 是分析方法，不承载具体项目表/字段口径。"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True)
class AgentSkill:
    id: str
    name: str
    version: int
    description: str
    triggers: tuple[str, ...]
    instructions: str
    allowed_actions: frozenset[str] = field(default_factory=frozenset)
    tags: tuple[str, ...] = ()

    def as_dict(self) -> dict:
        return {
            "id": self.id,
            "name": self.name,
            "version": self.version,
            "description": self.description,
            "triggers": list(self.triggers),
            "allowed_actions": sorted(self.allowed_actions),
            "tags": list(self.tags),
        }

    def prompt_block(self) -> str:
        actions = "、".join(sorted(self.allowed_actions)) or "沿用 Agent 默认工具"
        return (
            "\n\n## 已加载分析 Skill\n"
            f"- Skill: {self.name} (`{self.id}` v{self.version})\n"
            f"- 适用说明: {self.description}\n"
            f"- 允许动作: {actions}\n"
            "- 必须遵循的方法:\n"
            f"{self.instructions.strip()}\n"
            "Skill 只规定分析方法；表、字段、指标口径必须从语义层读取，禁止写死或猜测。"
        )
