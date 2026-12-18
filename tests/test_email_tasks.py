
from unittest.mock import patch

from app.tasks.email_tasks import send_processed_image_email


def test_send_processed_image_email():
    with patch('app.tasks.email_tasks.send_email') as mock_send_email:
        send_processed_image_email.run(
            recipient='recipient@example.com',
            image_path='uploads/processed/image.png',
        )

    mock_send_email.assert_called_once_with(
        recipient='recipient@example.com',
        subject='Обработка изображения завершена',
        body='Ваше изображение успешно обработано. Результат находится во вложении.',
        attachments=['uploads/processed/image.png'],
    )
