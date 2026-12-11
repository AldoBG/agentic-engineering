import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.routes.tareas import reset_tareas_db


@pytest.fixture(autouse=True)
def limpiar_db() -> None:
    """Limpia el estado en memoria antes de cada prueba."""
    reset_tareas_db()


client = TestClient(app)


def test_health_check() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_crear_y_listar_tareas() -> None:
    crear = client.post(
        "/tareas",
        json={"titulo": "Configurar proyecto", "descripcion": "Estructura inicial"},
    )
    assert crear.status_code == 201
    data = crear.json()
    assert data["id"] == 1
    assert data["titulo"] == "Configurar proyecto"
    assert data["completada"] is False

    listar = client.get("/tareas")
    assert listar.status_code == 200
    assert len(listar.json()) == 1


def test_obtener_actualizar_y_eliminar_tarea() -> None:
    creada = client.post("/tareas", json={"titulo": "Escribir pruebas"}).json()
    tarea_id = creada["id"]

    obtener = client.get(f"/tareas/{tarea_id}")
    assert obtener.status_code == 200
    assert obtener.json()["titulo"] == "Escribir pruebas"

    actualizar = client.patch(f"/tareas/{tarea_id}", json={"completada": True})
    assert actualizar.status_code == 200
    assert actualizar.json()["completada"] is True

    eliminar = client.delete(f"/tareas/{tarea_id}")
    assert eliminar.status_code == 204

    no_encontrada = client.get(f"/tareas/{tarea_id}")
    assert no_encontrada.status_code == 404


def test_tarea_inexistente_retorna_404() -> None:
    assert client.get("/tareas/999").status_code == 404
    assert client.patch("/tareas/999", json={"completada": True}).status_code == 404
    assert client.delete("/tareas/999").status_code == 404
