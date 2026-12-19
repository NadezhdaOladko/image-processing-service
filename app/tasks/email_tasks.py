from celery_app import celery
from app.services.email_service import send_email


@celery.task
def send_processed_image_email(recipient: str, image_path: str) -> None:
    """Send a processed image to the user by email."""

    send_email(
        recipient=recipient,
        subject='Обработка изображения завершена',
        body='Ваше изображение успешно обработано. Результат находится во вложении.',
        attachments=[image_path],
    )