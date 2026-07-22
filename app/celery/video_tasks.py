from app.celery.celery_app import celery_app
from app.core.db import SessionLocal
from app.models.video import Video, VideoStatus
import app.services.video as video_service


@celery_app.task(bind=True,
                 autoretry_for=(Exception,),
                 retry_backoff=True,
                 max_retries=3)
def generate_thumbnail_task(self, video_id: int):
    db = SessionLocal()
    video_service.generate_thumbnail(db, video_id)
