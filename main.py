from fastapi import FastAPI

app = FastAPI(title="To-Do API", version="0.1.0")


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
