"""Application entry point: uvicorn app.main:app."""

from fastapi import FastAPI

from app.routes import reports, task_detail, tasks
from app.store import TaskStore


def create_app() -> FastAPI:
    application = FastAPI(title="Taskboard", version="0.1.0")
    application.state.task_store = TaskStore()
    application.include_router(tasks.router)
    application.include_router(task_detail.router)
    application.include_router(reports.router)

    @application.get("/health", tags=["health"])
    def health() -> dict[str, str]:
        return {"status": "ok"}

    return application


app = create_app()
