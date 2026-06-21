"""Flask application factory for subscriber management."""

from __future__ import annotations

from flask import Flask, flash, redirect, render_template, request, url_for

from .subscribers import SubscriberManager


def create_app(manager: SubscriberManager | None = None) -> Flask:
    """Create the web application with an injectable subscriber manager."""
    app = Flask(__name__, template_folder="../templates", static_folder="../static")
    app.config.from_mapping(SECRET_KEY="development-only-change-me")
    subscriber_manager = manager or SubscriberManager()

    @app.get("/")
    def index() -> str:
        return render_template("index.html", subscribers=subscriber_manager.list())

    @app.post("/subscribe")
    def subscribe():
        try:
            added = subscriber_manager.add(request.form.get("email", ""))
        except ValueError:
            flash("Podaj poprawny adres email.", "error")
        else:
            message = "Dodano subskrybenta." if added else "Ten adres jest już zapisany."
            flash(message, "success" if added else "info")
        return redirect(url_for("index"))

    return app
