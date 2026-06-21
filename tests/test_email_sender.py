import smtplib
from unittest.mock import Mock

from mailer.email_sender import EmailSender


def test_send_email_to_single_subscriber() -> None:
    smtp_client = Mock()
    sender = EmailSender(smtp_client, "mailer@example.com")
    result = sender.send("user@example.com", "Subject", "Body")
    assert result.success is True
    message = smtp_client.send_message.call_args.args[0]
    assert message["To"] == "user@example.com"
    assert message["Subject"] == "Subject"


def test_send_email_failure() -> None:
    smtp_client = Mock()
    smtp_client.send_message.side_effect = smtplib.SMTPException("offline")
    sender = EmailSender(smtp_client, "mailer@example.com")
    result = sender.send("user@example.com", "Subject", "Body")
    assert result.success is False
    assert result.error == "offline"


def test_send_rejects_invalid_recipient_without_smtp_call() -> None:
    smtp_client = Mock()
    sender = EmailSender(smtp_client, "mailer@example.com")
    result = sender.send("invalid", "Subject", "Body")
    assert result.success is False
    smtp_client.send_message.assert_not_called()
