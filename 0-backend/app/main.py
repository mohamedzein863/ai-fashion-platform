from contextlib import asynccontextmanager

from fastapi import FastAPI
from sqlalchemy import text

from app.core.config import settings
from app.database.database import engine
from app.exceptions.handlers import register_exception_handlers
from app.shared.response import APIResponse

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

@app.get("/")
async def root():

    return APIResponse.success(
        message="AI Fashion Platform is running",
        data={
            "version": settings.APP_VERSION
        }
    )


@app.get("/health")
async def health():
    return {
        "status": "healthy"
    }

from app.exceptions.handlers import APIException


@app.get("/error")
async def test_error():
    raise APIException(
        status_code=400,
        message="This is a custom exception."
    )

@app.get("/test-success")
async def test_success():

    return APIResponse.success(
        message="Everything is working",
        data={
            "database": "Connected",
            "logging": "Enabled"
        }
    )


@app.get("/test-error")
async def test_error():

    return APIResponse.error(
        message="This is a sample error",
        status_code=400
    )