"""Skill 注册、查询与第一版确定性路由。"""

from __future__ import annotations

from functools import lru_cache

from app.services.agent.skills.builtins import BUILTIN_SKILLS
from app.services.agent.skills.models import AgentSkill


class SkillRegistry:
    def __init__(self, skills: tuple[AgentSkill, ...] = BUILTIN_SKILLS):
        self._skills = {skill.id: skill for skill in skills}

    def list(self) -> list[AgentSkill]:
        return sorted(self._skills.values(), key=lambda skill: skill.id)

    def get(self, skill_id: str) -> AgentSkill | None:
        return self._skills.get(skill_id)

    def match(self, question: str) -> AgentSkill | None:
        text = question.casefold()
        ranked: list[tuple[int, int, str, AgentSkill]] = []
        for skill in self._skills.values():
            hits = [trigger for trigger in skill.triggers if trigger.casefold() in text]
            if hits:
                ranked.append((len(hits), max(map(len, hits)), skill.id, skill))
        if not ranked:
            return None
        return max(ranked, key=lambda item: (item[0], item[1], item[2]))[3]

    def resolve(self, selection: str | None, question: str) -> AgentSkill | None:
        selected = (selection or "none").strip()
        if selected in {"", "none"}:
            return None
        if selected == "auto":
            return self.match(question)
        return self.get(selected)


@lru_cache
def get_skill_registry() -> SkillRegistry:
    return SkillRegistry()
