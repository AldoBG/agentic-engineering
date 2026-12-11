import os

from fastapi import FastAPI

from app.routes.tareas import router as tareas_router


def create_app() -> FastAPI:
    """Crea y configura la instancia principal de FastAPI."""
    app = FastAPI(
        title=os.getenv("APP_NAME", "API de Tareas"),
        version="0.1.0",
        description="API REST base para la gestión de tareas.",
    )

    @app.get("/health", tags=["sistema"])
    def health_check() -> dict[str, str]:
        """Verifica que el servicio esté activo."""
        return {"status": "ok"}

    app.include_router(tareas_router)
    return app


app = create_app()
