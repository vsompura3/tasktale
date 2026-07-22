from fastapi import APIRouter, UploadFile, Depends, File
from sqlalchemy.orm import Session
from starlette import status
from app.celery.video_tasks import generate_thumbnail_task
from app.core.deps import get_db
from app.schemas.response import APIResponse
from app.schemas.video import VideoUploadResponse
from app.services.video import save_video, create_video_record
from app.services.user import get_current_user
from app.models.user import User

router = APIRouter(prefix="/uploads", tags=["Uploads"])


@router.post('', status_code=status.HTTP_201_CREATED,
             response_model=APIResponse[VideoUploadResponse])
def upload_video(
        file: UploadFile = File(...),
        current_user: User = Depends(get_current_user),
        db: Session = Depends(get_db)
):
    file_path = save_video(file, current_user.id)

    video = create_video_record(db, filename=file.filename, filepath=file_path, user_id=current_user.id)

    task = generate_thumbnail_task.delay(video.id)

    return {
        "status": True,
        "status_code": status.HTTP_201_CREATED,
        "message": "Video upload is in progress.",
        "data": {
            "video_id": video.id,
            "task_id": task.id,
            "status": video.status
        }
    }
