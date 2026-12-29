# Job-Track

A tracker for job applications: which companies you applied to, for what role, and where each application stands.

**Status:** early stage. The PostgreSQL database, the `applications` table and the Python connection are working. There is no app or web page yet.

## Requirements

- [Docker Desktop](https://www.docker.com/products/docker-desktop/)
- Python 3.10 or newer (developed on 3.14)
- Git Bash, if you are on Windows. The commands below are written for it.

## Setup

Run these from the project folder, with Docker Desktop open.

1. Create your settings file, then open `.env` and replace `change-me` with your own password:

   ```bash
   cp .env.example .env
   ```

2. Start the database:

   ```bash
   docker compose up -d --wait
   ```

3. Create the table:

   ```bash
   docker compose exec -T db psql -U jobtrack -d jobtrack < db/schema.sql
   ```

4. Install the Python packages:

   ```bash
   python -m venv .venv
   .venv/Scripts/python -m pip install -r requirements.txt
   ```

5. Test the connection:

   ```bash
   .venv/Scripts/python db/connection.py
   ```

   You should see `Connected to 'jobtrack' as 'jobtrack'` and the PostgreSQL version.

On macOS or Linux, use `.venv/bin/python` instead of `.venv/Scripts/python`.

## Everyday commands

| To do this | Run |
|---|---|
| Start the database | `docker compose up -d` |
| Stop it and keep the data | `docker compose down` |
| Check that it is running | `docker compose ps` |
| Open a SQL prompt (`\q` to quit) | `winpty docker compose exec db psql -U jobtrack -d jobtrack` |

> **Warning:** `docker compose down -v` permanently deletes the database and everything in it.

## Connecting with DBeaver

Create a new **PostgreSQL** connection with these details:

| Field | Value |
|---|---|
| Host | `127.0.0.1` |
| Port | `5432` |
| Database | `jobtrack` |
| Username | `jobtrack` |
| Password | `POSTGRES_PASSWORD` from your `.env` |

## The `applications` table

| Column | Type | Notes |
|---|---|---|
| `id` | uuid | Random unique ID, assigned automatically |
| `company` | text | Required |
| `role` | text | Required |
| `status` | text | `saved` (default), `applied`, `interviewing`, `offer`, `rejected` or `withdrawn` |
| `applied_on` | date | Blank until you apply |
| `url` | text | Link to the job posting |
| `notes` | text | Anything worth remembering |
| `created_at` | timestamp | Filled in automatically |

Add an application:

```sql
INSERT INTO public.applications (company, role, status, applied_on)
VALUES ('Example Co', 'Data Analyst', 'applied', '2026-12-29');
```

List them, newest first:

```sql
SELECT * FROM public.applications ORDER BY created_at DESC;
```

## Files

| File | Purpose |
|---|---|
| `compose.yaml` | Runs PostgreSQL 17 in Docker |
| `db/schema.sql` | Creates the `applications` table |
| `db/connection.py` | `get_connection()` for Python code (`from db.connection import get_connection`); run it directly to test the connection |
| `requirements.txt` | Python packages |
| `.env.example` | Template for `.env` |
| `.env` | Your settings and password. Git ignores it; never commit it. |

## Troubleshooting

- **Connection refused:** the database is not running. Open Docker Desktop, then run `docker compose up -d`.
- **Password authentication failed:** `.env` does not match the password the database was created with. PostgreSQL reads `.env` only the first time it starts, so editing the file later does not change the password.
- **`SQLITE_ERROR` in DBeaver:** the script is attached to a different connection. Switch it to `jobtrack` in the toolbar.
- **New rows not showing in DBeaver:** click in the Data tab and press F5.
