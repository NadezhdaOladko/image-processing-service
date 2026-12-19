from celery_app import celery
from app import create_app
from app.services.subscriber_service import get_subscribers
from app.services.email_service import send_email


@celery.task
def send_weekly_newsletter() -> None:
    """Send a weekly newsletter to all registered subscribers."""

    app = create_app()

    with app.app_context():
        subscribers = get_subscribers()

    for recipient in subscribers:
        send_email(
            recipient=recipient,
            subject='Еженедельная рассылка',
            body=(
                'Здравствуйте!\n\n'
                'Это еженедельная рассылка нашего сервиса '
                'обработки изображений.\n\n'
                'Спасибо, что пользуетесь нашим сервисом!'
            ),
        )
