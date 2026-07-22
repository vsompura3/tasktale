from datetime import datetime
from typing import Optional
from pydantic import BaseModel, UUID4, Field


class TaskBase(BaseModel):
    title: str = Field(..., max_length=60, min_length=1, description="Task title")
    description: str = Field(..., max_length=400, min_length=1, description="Task description")

    model_config = {
        "extra": "forbid",
        "from_attributes": True
    }


class TaskCreate(TaskBase):
    pass


class TaskUpdate(BaseModel):
    title: Optional[str] = Field(default=None, max_length=60, min_length=1, description="Task title")
    description: Optional[str] = Field(default=None, max_length=400, min_length=1, description="Task description")
    completed: Optional[bool] = None

    model_config = {
        "extra": "forbid",
        "from_attributes": True
    }


class TaskResponse(TaskBase):
    id: UUID4
    completed: bool
    created_at: datetime
    updated_at: Optional[datetime] = None
