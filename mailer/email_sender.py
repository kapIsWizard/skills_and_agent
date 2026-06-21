"""Email delivery separated from SMTP client construction."""

from __future__ import annotations

import smtplib
from dataclasses import dataclass
from email.message import EmailMessage
from typing import Protocol

from .validators import EmailValidator


class SMTPClient(Protocol):
    """Minimal SMTP interface required by :class:`EmailSender`."""

    def send_message(self, message: EmailMessage) -> object:
        """Send an email message."""


@dataclass(frozen=True)
class SendResult:
    """Outcome returned instead of leaking SMTP exceptions to callers."""

    success: bool
    error: str | None = None


class EmailSender:
    """Build and send messages through an injected SMTP client."""

    def __init__(self, smtp_client: SMTPClient, sender_address: str) -> None:
        if not EmailValidator.validate(sender_address):
            raise ValueError("Invalid sender address")
        self._smtp_client = smtp_client
        self._sender_address = sender_address.strip().lower()

    def send(self, recipient: str, subject: str, body: str) -> SendResult:
        """Send one plain-text email and return a structured result."""
        if not EmailValidator.validate(recipient):
            return SendResult(False, "Invalid recipient address")
        if not subject.strip():
            return SendResult(False, "Subject cannot be empty")

        message = EmailMessage()
        message["From"] = self._sender_address
        message["To"] = recipient.strip().lower()
        message["Subject"] = subject.strip()
        message.set_content(body)
        try:
            self._smtp_client.send_message(message)
        except (smtplib.SMTPException, OSError) as exc:
            return SendResult(False, str(exc) or exc.__class__.__name__)
        return SendResult(True)
