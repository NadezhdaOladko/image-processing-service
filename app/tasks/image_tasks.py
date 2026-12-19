from app.services.image_service import blur_image, get_output_path
from app.tasks.email_tasks import send_processed_image_email
from celery_app import celery


@celery.task
def blur_image_task(input_path: str, recipient: str) -> str:
    """Blur an image, send the result by email and return its path."""

    output_path = get_output_path(input_path)

    blur_image(
        input_path=input_path,
        output_path=output_path,
    )

    send_processed_image_email.delay(
        recipient=recipient,
        image_path=output_path,
    )

    return output_path