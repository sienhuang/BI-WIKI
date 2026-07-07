# domain 层:纯领域模型与接口,不依赖 FastAPI / SQLAlchemy 等具体技术。
# services 层只认这里定义的模型与 WikiRepository 接口;infra 层提供实现。
