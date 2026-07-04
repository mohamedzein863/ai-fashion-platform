from contextlib import asynccontextmanager

from fastapi import FastAPI
from sqlalchemy import text

from app.core.config import settings
from app.database.database import engine
from app.exceptions.handlers import register_exception_handlers
from app.shared.response import APIResponse
from app.modules.auth.router import router as auth_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
        from app.core.logging import logger
        logger.info("Database Connected Successfully")
    except Exception as e:
        print("❌ Database Connection Failed")
        logger.exception(e)

    yield


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="Enterprise AI-Powered Fashion E-Commerce Platform",
    lifespan=lifespan,
)

register_exception_handlers(app)
app.include_router(auth_router)

from app.api.router import api_router
app.include_router(api_router)