from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from sqlalchemy.exc import IntegrityError
from typing import Any


class AppException(Exception):
    def __init__(
        self,
        status_code: int,
        code: str,
        message: str,
        details: Any = None
    ):
        self.status_code = status_code
        self.code = code
        self.message = message
        self.details = details


class AuthException(AppException):
    def __init__(self, code: str, message: str, details: Any = None):
        super().__init__(status_code=401, code=code, message=message, details=details)


class ValidationException(AppException):
    def __init__(self, code: str, message: str, details: Any = None):
        super().__init__(status_code=400, code=code, message=message, details=details)


class NotFoundException(AppException):
    def __init__(self, code: str, message: str, details: Any = None):
        super().__init__(status_code=404, code=code, message=message, details=details)


class PermissionException(AppException):
    def __init__(self, code: str, message: str, details: Any = None):
        super().__init__(status_code=403, code=code, message=message, details=details)


class RateLimitException(AppException):
    def __init__(self, code: str, message: str, details: Any = None):
        super().__init__(status_code=429, code=code, message=message, details=details)


async def app_exception_handler(request: Request, exc: AppException) -> JSONResponse:
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "success": False,
            "error": {
                "code": exc.code,
                "message": exc.message,
                "details": exc.details
            }
        }
    )


async def validation_exception_handler(request: Request, exc: RequestValidationError) -> JSONResponse:
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content={
            "success": False,
            "error": {
                "code": "VAL_001",
                "message": "Validation error",
                "details": exc.errors()
            }
        }
    )


async def integrity_error_handler(request: Request, exc: IntegrityError) -> JSONResponse:
    return JSONResponse(
        status_code=status.HTTP_400_BAD_REQUEST,
        content={
            "success": False,
            "error": {
                "code": "VAL_002",
                "message": "Database integrity error",
                "details": str(exc.orig)
            }
        }
    )


def register_exception_handlers(app: FastAPI) -> None:
    app.add_exception_handler(AppException, app_exception_handler)
    app.add_exception_handler(RequestValidationError, validation_exception_handler)
    app.add_exception_handler(IntegrityError, integrity_error_handler)
