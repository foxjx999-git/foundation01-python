from fastapi import FastAPI

from api.routers import router as logs_router
from api.logging_config import setup_logging
from api.health_router import router as health_router


setup_logging()

app = FastAPI(
    title="Python Foundation Learning API",
    version="0.1.0",
    description="一个用于练习 Python 工程基础和 FastAPI 接口开发的学习记录 API",
)

app.include_router(health_router)
app.include_router(logs_router)




