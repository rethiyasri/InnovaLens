from pydantic import BaseModel, Field


class SuccessResponse(BaseModel):
    success: bool = True
    message: str = "Operation successful"


class PaginatedResponse(BaseModel):
    total: int
    page: int
    limit: int
    pages: int
