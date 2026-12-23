# FastAPI Boilerplate

Minimal, production-ready FastAPI starter with a clean, scalable layout.

## Requirements

- Python 3.11+
- [uv](https://docs.astral.sh/uv/) (recommended) or pip

## Install

With uv:

```bash
uv sync --extra dev
```

With pip:

```bash
python -m venv .venv
source .venv/bin/activate    # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
```

## Configure environment variables

```bash
cp .env.example .env    # Windows: copy .env.example .env
```

Settings are read from the process environment first, then `.env`.
All values are optional and have defaults.

| Variable      | Default                | Description                             |
| ------------- | ---------------------- | --------------------------------------- |
| `APP_NAME`    | `FastAPI Boilerplate`  | Title shown in the OpenAPI docs         |
| `APP_VERSION` | `0.1.0`                | Version shown in the OpenAPI docs       |
| `DEBUG`       | `false`                | Enables FastAPI debug mode              |
| `API_PREFIX`  | `""`                   | Path prefix mounted for all API routes  |

Never commit `.env` — it is git-ignored. Only `.env.example` is tracked.

## Run

```bash
uv run uvicorn app.main:app --reload
```

Without uv (inside the activated virtualenv):

```bash
uvicorn app.main:app --reload
```

Server listens on http://127.0.0.1:8000.

## Endpoints

| Method | Path | Response                      |
| ------ | ---- | ----------------------------- |
| GET    | `/`  | `{"message": "Hello, World!"}` |
| GET    | `/health` | `{"status": "ok"}` |

```bash
curl http://127.0.0.1:8000/
```

```bash
curl http://127.0.0.1:8000/health
```

## API documentation

FastAPI generates the OpenAPI schema automatically:

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc
- Raw schema: http://127.0.0.1:8000/openapi.json

## Test

```bash
uv run pytest
```

## Lint and format

```bash
uv run ruff check .
uv run ruff format .
```
