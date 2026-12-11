# API de Tareas (FastAPI)

Proyecto base en Python con FastAPI, pruebas automatizadas con `pytest` y soporte para contenedores con Docker.

## Estructura del proyecto

```text
.
├── README.md
├── Dockerfile
├── docker-compose.yml
├── .dockerignore
├── .gitignore
├── .env.example
├── pytest.ini
├── requirements.txt
├── app/
│   ├── __init__.py
│   ├── main.py
│   └── routes/
│       ├── __init__.py
│       └── tareas.py
├── tests/
│   └── test_api.py
└── docs/
    └── producto.md
```

## Requisitos

- Python 3.11+
- Git
- Docker y Docker Compose (opcional, para ejecución en contenedor)

## Ejecución local

1. Crear y activar un entorno virtual:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

2. Instalar dependencias:

   ```bash
   pip install -r requirements.txt
   ```

3. Copiar variables de entorno:

   ```bash
   cp .env.example .env
   ```

4. Iniciar el servidor de desarrollo:

   ```bash
   uvicorn app.main:app --reload
   ```

La API estará disponible en `http://localhost:8000` y la documentación interactiva en `http://localhost:8000/docs`.

## Ejecución con Docker

```bash
docker compose up --build
```

## Pruebas

```bash
pytest
```
o
```bash
docker compose run --rm app pytest
```

## Para detenerlo
`Ctrl + C`, y luego `docker compose down`.# repo-base-harnesseng
