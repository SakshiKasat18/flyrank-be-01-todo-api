# To-Do REST API

A simple in-memory To-Do REST API built with Python and FastAPI, supporting full Create, Read, Update, and Delete (CRUD) operations with Swagger UI documentation.

## Setup & Run

1. **Clone the repository:**
   ```bash
   git clone https://github.com/SakshiKasat18/flyrank-be-01-todo-api.git
   cd flyrank-be-01-todo-api
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Start the server:**
   ```bash
   uvicorn main:app --reload
   ```

The API will be available at `http://127.0.0.1:8000`, and interactive Swagger UI documentation at `http://127.0.0.1:8000/docs`.

> **Note:** Tasks are stored in memory with three pre-filled examples. Data resets whenever the server restarts.

## Endpoints

| Operation | Method | Endpoint | Purpose |
| :--- | :--- | :--- | :--- |
| Root | `GET` | `/` | API name, version, and endpoints |
| Health | `GET` | `/health` | Health check (`{"status": "ok"}`) |
| List | `GET` | `/tasks` | List all tasks |
| Read | `GET` | `/tasks/{id}` | Get a single task by ID |
| Create | `POST` | `/tasks` | Create a new task |
| Update | `PUT` | `/tasks/{id}` | Update a task's `title` and/or `done` |
| Delete | `DELETE` | `/tasks/{id}` | Delete a task |

## Example `curl -i` Output

```bash
$ curl -i http://127.0.0.1:8000/tasks
HTTP/1.1 200 OK
date: Mon, 07 Dec 2026 21:34:00 GMT
server: uvicorn
content-length: 147
content-type: application/json

[{"id":1,"title":"Buy groceries","done":false},{"id":2,"title":"Read FastAPI docs","done":true},{"id":3,"title":"Build CRUD endpoints","done":false}]
```

## Swagger UI

![Swagger UI](docs/swagger.png)
