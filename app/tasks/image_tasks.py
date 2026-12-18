from celery_app import celery
from app.services.image_service import blur_image, get_output_path
from app.tasks.email_tasks import send_processed_image_email


@celery.task
def blur_image_task(input_path: str, recipient: str) -> str:
    output_path = get_output_path(input_path)

    blur_image(
        input_path=input_path,
        output_path=output_path
    )

    send_processed_image_email.delay(
        recipient=recipient,
        image_path=output_path
    )

    return output_path