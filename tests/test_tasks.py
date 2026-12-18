from unittest.mock import patch

from app.tasks.image_tasks import blur_image_task


def test_blur_image_task():
    input_path = 'uploads/original/photo.png'
    output_path = 'uploads/processed/photo.png'
    recipient = 'recipient@example.com'

    with (
        patch('app.tasks.image_tasks.get_output_path', return_value=output_path) as mock_get_path,
        patch('app.tasks.image_tasks.blur_image') as mock_blur,
        patch('app.tasks.image_tasks.send_processed_image_email.delay') as mock_send_email,
    ):
        result = blur_image_task.run(
            input_path=input_path,
            recipient=recipient,
        )

    mock_get_path.assert_called_once_with(input_path)

    mock_blur.assert_called_once_with(
        input_path=input_path,
        output_path=output_path,
    )

    mock_send_email.assert_called_once_with(
        recipient=recipient,
        image_path=output_path,
    )

    assert result == output_path
