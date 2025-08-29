from celery import Celery
import os
from dotenv import load_dotenv

load_dotenv()

celery_app = Celery(
    "lemona",
    broker=os.getenv("REDIS_URL", "redis://localhost:6379/0"),
    backend=os.getenv("REDIS_URL", "redis://localhost:6379/0"),
    include=["tasks.ocr", "tasks.pricing", "tasks.basket"]
)

celery_app.conf.update(
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    timezone="Australia/Sydney",
    enable_utc=True,
    beat_schedule={
        "refresh-prices": {
            "task": "tasks.pricing.refresh_store_prices",
            "schedule": 86400.0,  # Daily
        },
        "fetch-catalogues": {
            "task": "tasks.pricing.fetch_weekly_catalogues",
            "schedule": {"hour": 6, "minute": 0, "day_of_week": "1,3"},  # Mon & Wed at 6 AM
        },
    }
)
