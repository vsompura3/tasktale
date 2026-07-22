from pydantic import BaseModel

class VideoUploadResponse(BaseModel):
    video_id: int
    task_id: str
    status: str