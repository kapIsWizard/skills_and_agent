"""Mailer package public API."""

from .email_sender import EmailSender, SendResult
from .subscribers import SubscriberManager
from .validators import EmailValidator

__all__ = ["EmailSender", "EmailValidator", "SendResult", "SubscriberManager"]
