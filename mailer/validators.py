"""Validation helpers used by the Mailer application."""

from __future__ import annotations

import re
from typing import Final


class EmailValidator:
    """Validate email addresses with a deliberately simplified RFC 5322 rule."""

    MAX_LENGTH: Final[int] = 254
    PATTERN: Final[re.Pattern[str]] = re.compile(
        r"^[a-zA-Z0-9.!#$%&'*+/=?^_`{|}~-]+@"
        r"[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?"
        r"(?:\.[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?)+$"
    )

    @classmethod
    def validate(cls, email: object) -> bool:
        """Return whether *email* is a supported, well-formed address."""
        if not isinstance(email, str):
            return False
        candidate = email.strip()
        if not candidate or len(candidate) > cls.MAX_LENGTH:
            return False
        local_part = candidate.rpartition("@")[0]
        if len(local_part) > 64 or ".." in local_part:
            return False
        return cls.PATTERN.fullmatch(candidate) is not None
