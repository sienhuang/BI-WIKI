"""导入各 step 模块以触发 @step 注册。

`import app.services.ingest.steps` 后,STEP_REGISTRY 即包含全部内置步骤。
"""

from __future__ import annotations

from app.services.ingest.steps import (  # noqa: F401 - 仅为副作用(注册 step)
    classify,
    document,
    extract,
    metrics,
    persist,
    reviews,
    tables,
)
from app.services.ingest.steps.base import (  # noqa: F401
    STEP_REGISTRY,
    get_step,
    register_step,
    run_step_guarded,
    step,
)
