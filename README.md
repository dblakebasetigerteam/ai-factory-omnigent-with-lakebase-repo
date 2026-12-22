# Taskboard

A small FastAPI task service for demonstrating an AI coding factory. Agents can
pick up independent bug fixes and features, add pytest coverage, and open pull
requests for review.

Python 3.11 or newer is required.

## Run locally

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -c constraints.txt -e '.[dev]'
uvicorn app.main:app --reload
```

Open <http://127.0.0.1:8000/docs> for the interactive API documentation.

```bash
curl -X POST http://127.0.0.1:8000/tasks \
  -H 'Content-Type: application/json' \
  -d '{"title":"Pack lunch","description":"Bring fruit"}'
curl http://127.0.0.1:8000/tasks
curl 'http://127.0.0.1:8000/reports/search?q=fruit'
```

## API

| Method | Path | Behavior |
| --- | --- | --- |
| GET | `/health` | Returns `{"status":"ok"}`. |
| POST | `/tasks` | Creates a task; returns 201 with its integer ID. |
| GET | `/tasks` | Lists tasks in creation order. |
| GET | `/tasks/{task_id}` | Returns a task, or 404 if missing. |
| DELETE | `/tasks/{task_id}` | Deletes a task; returns an empty 204, or 404 if missing. |
| GET | `/reports/search?q=fruit` | Finds a substring in task titles or descriptions. |

New tasks have `completed: false`. Titles are required and have a 120-character
limit. Descriptions default to an empty string and have a 1,000-character limit.
Unknown request fields and invalid input return 422. Search queries must contain
1–120 characters. Search results follow creation order.

Data lives in memory, is isolated per application instance, and disappears on
restart. Run one server process. This demo has no authentication or durable
storage and is intended for local development with sample data.

## Test and lint

With the virtual environment activated:

```bash
pytest -q
ruff check .
```

CI runs these commands for pull requests and pushes to `main` on Python 3.11 and
3.14. Tests create a fresh application for each API test and need no external
services.

## Layout

- `app/main.py`: application factory and health route.
- `app/models.py`: request validation and response models.
- `app/store.py`: application-owned, thread-safe in-memory storage.
- `app/routes/`: collection, detail, and reporting endpoints.
- `app/search.py`: search matching logic.
- `tests/`: API and storage tests.

Keep changes small, cover behavior with pytest, and run lint before opening a PR.
