from fastapi import FastAPI

app = FastAPI(title="TP3 FastAPI")


@app.get("/")
def read_root():
    return {"message": "API TP3 FastAPI opérationnelle"}
