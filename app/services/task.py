from pydantic import UUID4
from sqlalchemy.orm import Session
import app.repositories.task as task_repository
from app.exceptions.base import AppException
from app.schemas.task import TaskCreate, TaskUpdate


def create_task(db: Session, task: TaskCreate, user_id: UUID4):
    """
    Orchestrates creating a task for the specific user.
    """
    return task_repository.create_task(db, task, user_id)


def get_tasks(db: Session, user_id: UUID4):
    """
    Orchestrates fetching tasks belonging only to the authenticated user.
    """
    return task_repository.get_tasks(db, user_id)


def get_task_by_id(db: Session, task_id: UUID4, user_id: UUID4):
    """
    Retrieves a task by ID ensuring it belongs to the active user.
    If the task does not exist or belongs to another user, raises a 404 exception.
    """
    task = task_repository.get_task_by_id(db, task_id, user_id)
    if task is None:
        raise AppException(status_code=404, message='Task not found')
    return task


def update_task(
        db: Session,
        task_id: UUID4,
        task_data: TaskUpdate,
        user_id: UUID4,
):
    """
    Updates a task only if it belongs to the active user.
    """
    task = get_task_by_id(db, task_id, user_id)
    return task_repository.update_task(
        db,
        task,
        task_data,
    )


def delete_task(db: Session, task_id: UUID4, user_id: UUID4):
    """
    Deletes a task only if it belongs to the active user.
    """
    task = get_task_by_id(db, task_id, user_id)
    task_repository.delete_task(db, task)
