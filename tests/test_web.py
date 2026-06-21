from mailer.subscribers import SubscriberManager
from mailer.web import create_app


def test_index_renders_subscribers() -> None:
    app = create_app(SubscriberManager(["user@example.com"]))
    app.config.update(TESTING=True)
    response = app.test_client().get("/")
    assert response.status_code == 200
    assert b"user@example.com" in response.data


def test_subscribe_validates_form_and_redirects() -> None:
    manager = SubscriberManager()
    app = create_app(manager)
    app.config.update(TESTING=True)
    response = app.test_client().post("/subscribe", data={"email": "invalid"})
    assert response.status_code == 302
    assert manager.list() == ()
