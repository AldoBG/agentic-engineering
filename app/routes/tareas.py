from fastapi import APIRouter, HTTPException, status
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field

router = APIRouter(prefix="/tareas", tags=["tareas"])


class TareaBase(BaseModel):
    """Esquema base para una tarea."""

    titulo: str = Field(..., min_length=1, max_length=120)
    descripcion: str | None = Field(default=None, max_length=500)
    completada: bool = False


class TareaCrear(TareaBase):
    """Esquema para crear una nueva tarea."""


class TareaActualizar(BaseModel):
    """Esquema para actualizar parcialmente una tarea existente."""

    titulo: str | None = Field(default=None, min_length=1, max_length=120)
    descripcion: str | None = Field(default=None, max_length=500)
    completada: bool | None = None


class Tarea(TareaBase):
    """Representación completa de una tarea."""

    id: int


_tareas_db: dict[int, Tarea] = {}
_siguiente_id: int = 1


def reset_tareas_db() -> None:
    """Reinicia el almacenamiento en memoria (útil para pruebas)."""
    global _siguiente_id
    _tareas_db.clear()
    _siguiente_id = 1


@router.get("", response_model=list[Tarea])
def listar_tareas() -> list[Tarea]:
    """Devuelve todas las tareas registradas."""
    return list(_tareas_db.values())


@router.post("", response_model=Tarea, status_code=status.HTTP_201_CREATED)
def crear_tarea(payload: TareaCrear) -> Tarea:
    """Crea una nueva tarea y la almacena en memoria."""
    global _siguiente_id
    tarea = Tarea(id=_siguiente_id, **payload.model_dump())
    _tareas_db[_siguiente_id] = tarea
    _siguiente_id += 1
    return tarea


@router.get("/{tarea_id}", response_model=Tarea)
def obtener_tarea(tarea_id: int) -> Tarea:
    """Obtiene una tarea por su identificador."""
    tarea = _tareas_db.get(tarea_id)
    if tarea is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tarea no encontrada",
        )
    return tarea


@router.patch("/{tarea_id}", response_model=Tarea)
def actualizar_tarea(tarea_id: int, payload: TareaActualizar) -> Tarea:
    """Actualiza los campos enviados de una tarea existente."""
    tarea = _tareas_db.get(tarea_id)
    if tarea is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tarea no encontrada",
        )
    actualizada = tarea.model_copy(update=payload.model_dump(exclude_unset=True))
    _tareas_db[tarea_id] = actualizada
    return actualizada


@router.delete("/{tarea_id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar_tarea(tarea_id: int) -> None:
    """Elimina una tarea por su identificador."""
    if tarea_id not in _tareas_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tarea no encontrada",
        )
    del _tareas_db[tarea_id]
