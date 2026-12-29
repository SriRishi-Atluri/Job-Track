"""Database connection for Job-Track. Run `python db/connection.py` to test it."""

import os
from pathlib import Path

import psycopg
from dotenv import load_dotenv

# .env is in the project folder, one level above this one.
load_dotenv(Path(__file__).resolve().parent.parent / ".env")


def get_connection() -> psycopg.Connection:
    """Open a connection using the settings in .env."""
    return psycopg.connect(
        host=os.environ["POSTGRES_HOST"],
        port=os.environ["POSTGRES_PORT"],
        dbname=os.environ["POSTGRES_DB"],
        user=os.environ["POSTGRES_USER"],
        password=os.environ["POSTGRES_PASSWORD"],
        connect_timeout=5,
    )


if __name__ == "__main__":
    with get_connection() as conn:
        name, user, version = conn.execute(
            "SELECT current_database(), current_user, current_setting('server_version')"
        ).fetchone()
        print(f"Connected to '{name}' as '{user}' (PostgreSQL {version})")
