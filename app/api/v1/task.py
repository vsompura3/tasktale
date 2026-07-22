from fastapi import APIRouter, Depends
from pydantic import UUID4
from sqlalchemy.orm import Session
from starlette import status
from app.core.deps import get_db
from app.schemas.response import APIResponse, success_response
from app.schemas.task import TaskCreate, TaskResponse, TaskUpdate
import app.services.task as task_service
from app.services.user import get_current_user
from app.models.user import User
from typing import List

router = APIRouter(prefix="/tasks", tags=["Tasks"])


@router.post(
    "",
    status_code=status.HTTP_201_CREATED,
    response_model=APIResponse[TaskResponse],
)
def create_task(
    task: TaskCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """
    Creates a new task owned by the current logged-in user.
    """
    task = task_service.create_task(db, task, current_user.id)
    return success_response(
        data=task,
        message="Task created successfully",
        status_code=status.HTTP_201_CREATED,
    )


@router.get(
    "",
    response_model=APIResponse[List[TaskResponse]],
)
def get_tasks(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """
    Retrieves all tasks belonging to the current logged-in user.
    """
    tasks = task_service.get_tasks(db, current_user.id)
    return success_response(
        data=tasks,
        message="Tasks retrieved successfully",
        status_code=status.HTTP_200_OK,
    )


@router.get(
    "/{task_id}",
    response_model=APIResponse[TaskResponse],
)
def get_task(
    task_id: UUID4,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """
    Retrieves a single task owned by the current user.
    """
    task = task_service.get_task_by_id(
        db,
        task_id,
        current_user.id,
    )
    return success_response(
        data=task,
        message="Task retrieved successfully",
        status_code=status.HTTP_200_OK,
    )


@router.patch(
    "/{task_id}",
    response_model=APIResponse[TaskResponse],
)
def update_task(
    task_id: UUID4,
    task: TaskUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """
    Updates a task owned by the current user.
    """
    updated_task = task_service.update_task(
        db,
        task_id,
        task,
        current_user.id,
    )
    return success_response(
        data=updated_task,
        message="Task updated successfully",
        status_code=status.HTTP_200_OK,
    )


@router.delete(
    "/{task_id}",
    response_model=APIResponse[None],
)
def delete_task(
    task_id: UUID4,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """
    Deletes a task owned by the current user.
    """
    task_service.delete_task(
        db,
        task_id,
        current_user.id,
    )
    return success_response(
        data=None,
        message="Task deleted successfully",
        status_code=status.HTTP_200_OK,
    )