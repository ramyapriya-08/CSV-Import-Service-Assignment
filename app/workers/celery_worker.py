from celery import Celery
from app.core.config import REDIS_URL

celery_app = Celery(
    "csv_import_service",
    broker=REDIS_URL,
    backend=REDIS_URL,
)

celery_app.conf.update(
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    timezone="UTC",
    enable_utc=True,
)

# Import the task module so its @celery_app.task functions get registered.
import app.tasks.csv_task  # noqa: E402,F401
