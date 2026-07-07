"""自进化④:团队词表 → glossary。

从真实问答里挖「未覆盖的高频业务词」→ LLM 提炼成候选词条 → 过 review 审批 →
落成 type=glossary 页 → 查询改写器立刻用上。miner 只建 review,从不直接建页(护栏)。
"""
