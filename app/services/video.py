from app.models.video import VideoStatus
import time
from pathlib import Path
import shutil
from pydantic import UUID4
from fastapi import UploadFile
from sqlalchemy.orm import Session
import app.repositories.video as video_repository

UPLOAD_DIR = Path("app/uploads/videos")


def save_video(file: UploadFile, user_id: UUID4) -> str:
    user_dir = UPLOAD_DIR / str(user_id)
    user_dir.mkdir(parents=True, exist_ok=True)

    destination = user_dir / file.filename

    with destination.open("wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    return str(destination)


def create_video_record(db: Session, filename: str, filepath: str, user_id: UUID4):
    return video_repository.create_video(db, filename, filepath, user_id)


def generate_thumbnail(
    db: Session,
    video_id: int
):
    video = video_repository.get_video_by_id(
        db,
        video_id
    )

    if not video:
        return

    try:
        video_repository.update_video_status(
            db,
            video,
            VideoStatus.PROCESSING.value
        )

        time.sleep(10)

        thumbnail_path = (
            f"uploads/thumbnails/{video.id}.jpg"
        )

        video.thumbnail_path = thumbnail_path

        video_repository.update_video_status(
            db,
            video,
            VideoStatus.COMPLETED.value
        )

        db.commit()

    except Exception:
        db.rollback()

        if video:
            video.status = VideoStatus.FAILED.value
            db.commit()

        raise