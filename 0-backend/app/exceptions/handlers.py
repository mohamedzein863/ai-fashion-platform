from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse


class APIException(Exception):
    def __init__(self, status_code: int, message: str):
        self.status_code = status_code
        self.message = message


def register_exception_handlers(app: FastAPI):

    @app.exception_handler(APIException)
    async def api_exception_handler(
        request: Request,
        exc: APIException
    ):
        return JSONResponse(
            status_code=exc.status_code,
            content={
                "success": False,
                "status_code": exc.status_code,
                "message": exc.message,
                "data": None
            }
        )