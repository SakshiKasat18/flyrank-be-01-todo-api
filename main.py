from fastapi import FastAPI

app = FastAPI(title="To-Do API", version="0.1.0")


@app.get("/")
def read_root():
    return {"message": "Hello, To-Do API!"}
