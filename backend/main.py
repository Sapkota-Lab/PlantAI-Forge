import os

from fastapi import FastAPI
from sqlalchemy import create_engine, text

engine = create_engine(os.environ["DATABASE_URL"])

app = FastAPI(title="PlantAI Forge")


@app.get("/health")
def health():
    """Check that the backend is running and can reach the database."""
    with engine.connect() as connection:
        connection.execute(text("SELECT 1"))
    return {"backend": "ok", "database": "ok"}
