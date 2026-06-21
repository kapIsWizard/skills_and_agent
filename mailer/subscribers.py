"""In-memory subscriber management."""

from __future__ import annotations

from collections.abc import Iterable

from .validators import EmailValidator


class SubscriberManager:
    """Store unique, normalized subscriber addresses."""

    def __init__(self, subscribers: Iterable[str] | None = None) -> None:
        self._subscribers: dict[str, None] = {}
        for email in subscribers or ():
            self.add(email)

    def add(self, email: str) -> bool:
        """Add a valid address and return whether the collection changed."""
        if not EmailValidator.validate(email):
            raise ValueError("Invalid email address")
        normalized = email.strip().lower()
        if normalized in self._subscribers:
            return False
        self._subscribers[normalized] = None
        return True

    def remove(self, email: str) -> bool:
        """Remove an address and return whether it existed."""
        normalized = email.strip().lower()
        if normalized not in self._subscribers:
            return False
        del self._subscribers[normalized]
        return True

    def list(self) -> tuple[str, ...]:
        """Return subscribers in insertion order as an immutable tuple."""
        return tuple(self._subscribers)
