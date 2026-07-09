"""自进化③:用户/团队画像。

从历史对话提炼「这个人是谁」(角色/领域/口径/风格),存 UserProfile 表。
阶段 A(影子模式):只提炼、存表,**不注入** system prompt——先观察质量。
护栏见 docs/self-evolution-design.md §15:稳定信号才转正,一次性的先落 tentative;
用户可见可纠偏(enabled/locked_fields)。
"""
