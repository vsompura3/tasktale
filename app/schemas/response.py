from typing import TypeVar, Generic, Optional, Any
from starlette import status

from pydantic import BaseModel

T = TypeVar("T")

class APIResponse(BaseModel, Generic[T]):
    status: bool
    status_code: int
    message: str
    data: Optional[T]

def success_response(data: Any = None, message: str = "Success", status_code: int = status.HTTP_200_OK) -> dict:
    return {
        "status": True,
        "status_code": status_code,
        "message": message,
        "data": data,
    }
