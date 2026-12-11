# Especificación de Producto: API de Tareas

## Objetivo

Proveer una API REST sencilla y extensible para administrar tareas pendientes, sirviendo como base para nuevos servicios o prototipos.

## Alcance inicial (MVP)

- **Estado del servicio**: `GET /health` para monitoreo básico.
- **Listado de tareas**: `GET /tareas` devuelve todas las tareas registradas.
- **Creación de tareas**: `POST /tareas` crea una tarea con título, descripción opcional y estado `completada`.
- **Consulta individual**: `GET /tareas/{tarea_id}` obtiene una tarea específica.
- **Actualización parcial**: `PATCH /tareas/{tarea_id}` permite modificar título, descripción o estado.
- **Eliminación**: `DELETE /tareas/{tarea_id}` elimina una tarea existente.

## Convenciones
- Los errores se devuelven como `{"error": "mensaje en español"}`.
- Cada grupo de endpoints vive en su propio archivo dentro de `app/routes/`.
- Los datos viven en memoria (no hay base de datos todavía).

## Próximos pasos sugeridos

1. Reemplazar el almacenamiento en memoria por una base de datos persistente (por ejemplo, PostgreSQL o SQLite).
2. Agregar autenticación y control de acceso por usuario.
3. Incorporar paginación y filtros en `GET /tareas`.
