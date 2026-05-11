from typing import Any, Generic, TypeVar
from pydantic import BaseModel

T = TypeVar("T")


class SuccessResponse(BaseModel, Generic[T]):
    success: bool = True
    message: str = "OK"
    data: T | None = None


class PaginatedResponse(BaseModel, Generic[T]):
    success: bool = True
    message: str = "OK"
    data: list[T]
    total: int
    page: int
    size: int
    pages: int


def ok(data: Any = None, message: str = "OK") -> dict:
    return {"success": True, "message": message, "data": data}


def paginated(
    data: list, total: int, page: int, size: int
) -> dict:
    pages = (total + size - 1) // size if size > 0 else 0
    return {
        "success": True,
        "message": "OK",
        "data": data,
        "total": total,
        "page": page,
        "size": size,
        "pages": pages,
    }
