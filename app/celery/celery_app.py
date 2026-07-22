from celery import Celery

celery_app = Celery(
    main="task_management",
    broker="pyamqp://guest:guest@localhost//",
    backend="redis://localhost:6379/0"
)

celery_app.conf.imports = (
    "app.celery.video_tasks",
)
