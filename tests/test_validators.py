import pytest

from mailer.validators import EmailValidator


@pytest.mark.parametrize(
    ("email", "expected"),
    [
        ("user@example.com", True),
        ("user+tag@domain.co.uk", True),
        (" invalid@example.com ", True),
        ("invalid@", False),
        ("@domain.com", False),
        ("user", False),
        ("first..last@example.com", False),
        ("", False),
        (None, False),
    ],
)
def test_email_validation(email: object, expected: bool) -> None:
    assert EmailValidator.validate(email) is expected


def test_email_validation_rejects_addresses_over_254_characters() -> None:
    email = f"user@{'a' * 245}.com"
    assert EmailValidator.validate(email) is False
