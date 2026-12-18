from unittest.mock import MagicMock

import app.services.email_service as email_service


def mock_smtp(monkeypatch):
    smtp = MagicMock()
    smtp.__enter__.return_value = smtp

    smtp_factory = MagicMock(return_value=smtp)
    monkeypatch.setattr(email_service.smtplib, 'SMTP', smtp_factory)

    return smtp, smtp_factory


def test_send_email_without_attachments(monkeypatch):
    smtp, smtp_factory = mock_smtp(monkeypatch)
    monkeypatch.setattr(email_service, 'MAIL_USE_TLS', True)

    email_service.send_email(
        recipient='recipient@example.com',
        subject='Test subject',
        body='Test message',
    )

    smtp_factory.assert_called_once_with(
        email_service.MAIL_SERVER,
        email_service.MAIL_PORT,
    )
    smtp.starttls.assert_called_once_with()
    smtp.login.assert_called_once_with(
        email_service.MAIL_USERNAME,
        email_service.MAIL_PASSWORD,
    )
    smtp.send_message.assert_called_once()

    message = smtp.send_message.call_args.args[0]

    assert message['To'] == 'recipient@example.com'
    assert message['From'] == email_service.MAIL_DEFAULT_SENDER
    assert message['Subject'] == 'Test subject'
    assert message.get_content() == 'Test message\n'
    assert list(message.iter_attachments()) == []


def test_send_email_with_attachment(monkeypatch, tmp_path):
    smtp, _ = mock_smtp(monkeypatch)

    image_path = tmp_path / 'processed.png'
    image_content = b'test image content'
    image_path.write_bytes(image_content)

    email_service.send_email(
        recipient='recipient@example.com',
        subject='Image ready',
        body='Your image is ready.',
        attachments=[str(image_path)],
    )

    smtp.send_message.assert_called_once()

    message = smtp.send_message.call_args.args[0]
    attachments = list(message.iter_attachments())

    assert len(attachments) == 1

    attachment = attachments[0]

    assert attachment.get_filename() == 'processed.png'
    assert attachment.get_content_type() == 'image/png'
    assert attachment.get_content() == image_content


def test_send_email_without_tls(monkeypatch):
    smtp, _ = mock_smtp(monkeypatch)
    monkeypatch.setattr(email_service, 'MAIL_USE_TLS', False)

    email_service.send_email(
        recipient='recipient@example.com',
        subject='Test subject',
        body='Test message',
    )

    smtp.starttls.assert_not_called()
    smtp.login.assert_called_once()
    smtp.send_message.assert_called_once()
