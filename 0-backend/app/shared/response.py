from typing import Any

from fastapi.responses import JSONResponse


class APIResponse:

    @staticmethod
    def success(
        data: Any = None,
        message: str = "Success",
        status_code: int = 200,
    ):
        return JSONResponse(
            status_code=status_code,
            content={
                "success": True,
                "status_code": status_code,
                "message": message,
                "data": data,
            },
        )

    @staticmethod
    def error(
        message: str,
        status_code: int = 400,
    ):
        return JSONResponse(
            status_code=status_code,
            content={
                "success": False,
                "status_code": status_code,
                "message": message,
                "data": None,
            },
        )