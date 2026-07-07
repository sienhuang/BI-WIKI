"""知识库二次提炼(Knowledge Refinement)。

对**已入库语料**做跨表知识/治理提炼,与 ingest 热路径解耦。
核心 `RefineAgent` 只靠注入依赖(repo/vectors/embedder),便于将来拆为独立进程。
设计:docs/knowledge-refinement-design.md。
"""
