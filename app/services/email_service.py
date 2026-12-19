import mimetypes
import smtplib
from email.message import EmailMessage
from pathlib import Path

from config import (
    MAIL_SERVER,
    MAIL_PORT,
    MAIL_USE_TLS,
    MAIL_USERNAME,
    MAIL_PASSWORD,
    MAIL_DEFAULT_SENDER,
)


def send_email(
    recipient: str,
    subject: str,
    body: str,
    attachments: list[str] | None = None,
) -> None:
    """Send an email with optional file attachments."""

    message = EmailMessage()
    message['Subject'] = subject
    message['From'] = MAIL_DEFAULT_SENDER
    message['To'] = recipient
    message.set_content(body)

    for attachment in attachments or []:
        path = Path(attachment)
        content_type, _ = mimetypes.guess_type(path.name)

        if content_type is None:
            content_type = 'application/octet-stream'

        maintype, subtype = content_type.split('/', 1)

        message.add_attachment(
            path.read_bytes(),
            maintype=maintype,
            subtype=subtype,
            filename=path.name,
        )

    with smtplib.SMTP(MAIL_SERVER, MAIL_PORT) as server:
        if MAIL_USE_TLS:
            server.starttls()

        server.login(MAIL_USERNAME, MAIL_PASSWORD)
        server.send_message(message)