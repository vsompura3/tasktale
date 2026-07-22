from pydantic import UUID4
from app.models.video import VideoStatus
from sqlalchemy.orm import Session
from app.models.video import Video


def create_video(
    db: Session,
    filename: str,
    file_path: str,
    user_id: UUID4
):
    video = Video(
        filename=filename,
        file_path=file_path,
        user_id=user_id
    )

    db.add(video)
    db.commit()
    db.refresh(video)

    return video

def get_video_by_id(
    db: Session,
    video_id: int
):
    return (
        db.query(Video)
        .filter(Video.id == video_id)
        .first()
    )


def update_video_status(
    db: Session,
    video: Video,
    status: str
):
    video.status = status
    db.commit()
    db.refresh(video)

    return video


def update_video_thumbnail(
    db: Session,
    video: Video,
    thumbnail_path: str
):
    video.thumbnail_path = thumbnail_path
    db.commit()
    db.refresh(video)

    return video