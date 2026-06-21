import pytest

from mailer.subscribers import SubscriberManager


def test_add_normalizes_and_prevents_duplicates() -> None:
    manager = SubscriberManager()
    assert manager.add(" User@Example.com ") is True
    assert manager.add("user@example.com") is False
    assert manager.list() == ("user@example.com",)


def test_add_rejects_invalid_address() -> None:
    with pytest.raises(ValueError, match="Invalid email"):
        SubscriberManager().add("not-an-email")


def test_remove_reports_whether_subscriber_existed() -> None:
    manager = SubscriberManager(["user@example.com"])
    assert manager.remove("USER@example.com") is True
    assert manager.remove("user@example.com") is False
