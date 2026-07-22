from fastapi import APIRouter
from app.api.v1.task import router as tasks_router
from app.api.v1.auth import router as auth_router
from app.api.v1.video import router as video_router

api_router = APIRouter()
api_router.include_router(tasks_router)
api_router.include_router(auth_router)
api_router.include_router(video_router)
