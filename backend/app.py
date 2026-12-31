import os
import sqlite3
from pathlib import Path
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

DB_PATH = os.getenv("DB_PATH", "/data/visits.db")

app = FastAPI(title="Cloud Resume Visitor Counter API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["GET"],
    allow_headers=["*"],
)


def init_db() -> None:
    Path(DB_PATH).parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS counter (
                id INTEGER PRIMARY KEY CHECK (id = 1),
                visits INTEGER NOT NULL DEFAULT 0
            )
            """
        )
        conn.execute("INSERT OR IGNORE INTO counter (id, visits) VALUES (1, 0)")
        conn.commit()


@app.get("/api/health")
def health():
    return {"status": "ok"}


@app.get("/api/visits")
def increment_visits():
    init_db()
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("UPDATE counter SET visits = visits + 1 WHERE id = 1")
        row = conn.execute("SELECT visits FROM counter WHERE id = 1").fetchone()
        conn.commit()
    return {"visits": row[0]}
