from celery import Celery
from celery.schedules import crontab

from config import REDIS_URL


celery = Celery(
    'image_processor',
    broker=REDIS_URL,
    backend=REDIS_URL,
    include=[
        'app.tasks.image_tasks',
        'app.tasks.email_tasks',
        'app.tasks.newsletter_tasks'
    ],
)

celery.conf.update(
    task_track_started=True,
    timezone='Asia/Almaty',
    enable_utc=True,
    beat_schedule={
        'weekly-newsletter': {
            'task': 'app.tasks.newsletter_tasks.send_weekly_newsletter',
            'schedule': crontab(
                day_of_week='monday',
                hour=9,
                minute=0,
            ),
        },
    },
)