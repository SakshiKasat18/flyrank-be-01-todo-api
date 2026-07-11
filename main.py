from fastapi import FastAPI, HTTPException

app = FastAPI(title="To-Do API", version="0.1.0")

tasks = [
    {"id": 1, "title": "Buy groceries", "done": False},
    {"id": 2, "title": "Read FastAPI docs", "done": True},
    {"id": 3, "title": "Build CRUD endpoints", "done": False},
]


@app.get("/")
def read_root():
    return {
        "name": "To-Do API",
        "version": "0.1.0",
        "endpoints": [
            "GET /",
            "GET /health",
            "GET /tasks",
            "GET /tasks/{id}",
            "POST /tasks",
            "PUT /tasks/{id}",
            "DELETE /tasks/{id}",
        ],
    }


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.get("/tasks")
def list_tasks():
    return tasks


@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            return task
    raise HTTPException(status_code=404, detail=f"Task with id {task_id} not found")
