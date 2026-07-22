from pydantic import UUID4
from sqlalchemy.orm import Session
from app.models.task import Task
from app.schemas.task import TaskCreate, TaskUpdate


def create_task(db: Session, task_data: TaskCreate, user_id: UUID4):
    """
    Creates a new task associated with the given user_id.
    """
    task = Task(**task_data.model_dump(), user_id=user_id)
    db.add(task)
    db.commit()
    db.refresh(task)
    return task


def get_tasks(db: Session, user_id: UUID4):
    """
    Retrieves all tasks belonging to a specific user.
    """
    return db.query(Task).filter(Task.user_id == user_id).all()


def get_task_by_id(db: Session, task_id: UUID4, user_id: UUID4):
    """
    Retrieves a single task by ID only if it belongs to the specified user.
    This prevents unauthorized users from accessing task details by guessing IDs.
    """
    return db.query(Task).filter(Task.id == task_id, Task.user_id == user_id).first()


def update_task(
        db: Session,
        task: Task,
        update_data: TaskUpdate,
):
    """
    Updates the task record in-place.
    Ownership check is handled by get_task_by_id prior to this call.
    """
    update_dict = update_data.model_dump(exclude_unset=True)
    for field, value in update_dict.items():
        setattr(task, field, value)
    db.commit()
    db.refresh(task)
    return task


def delete_task(db: Session, task: Task):
    """
    Deletes the task record.
    Ownership check is handled by get_task_by_id prior to this call.
    """
    db.delete(task)
    db.commit()
