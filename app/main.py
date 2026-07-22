from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.api.router import api_router
from app.core.db import engine, Base
from app.exceptions.base import AppException
from app.handlers.exception_handlers import app_exception_handler, validation_exception_handler

app = FastAPI()
Base.metadata.create_all(bind=engine)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(api_router, prefix=settings.api_version)

app.add_exception_handler(
    AppException,
    app_exception_handler,
)
app.add_exception_handler(
    RequestValidationError,
    validation_exception_handler
)


@app.get("/health")
def health_check():
    return {
        "status": "Server is up and running",
        "data": {
            "App name": settings.app_name,
            "Version": settings.version,
        }
    }
