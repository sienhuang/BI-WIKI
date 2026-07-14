"""BI 分析 agent(见 docs/bi-agent-design.md)。

M0:固定链路,产候选 SQL + 校验,**不执行**。
  suggest_sql(orchestrator) = resolve_terms → ground_tables → generate_sql → validate_sql。
"""
