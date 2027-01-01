"""Serve the built local demonstration dashboard and API from one origin."""

from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles


def mount_dashboard(application: FastAPI, directory: Path) -> None:
    if not (directory / "index.html").is_file():
        raise RuntimeError(
            "Dashboard build missing. Run npm --prefix apps/dashboard ci "
            "and npm --prefix apps/dashboard run build."
        )
    application.mount("/", StaticFiles(directory=directory, html=True), name="dashboard")


def create_app() -> FastAPI:
    from .main import app

    directory = Path(__file__).resolve().parents[3] / "apps" / "dashboard" / "dist"
    mount_dashboard(app, directory)
    return app
