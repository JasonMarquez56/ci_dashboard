# CI/Deployment Dashboard

A backend service that pulls build/deploy status from the GitHub Actions API, stores build history in PostgreSQL, and exposes it via a REST API — the foundation for a dashboard that surfaces build health and flags failing repos at a glance.

## Status

Backend core (Phase A) is complete: schema, GitHub Actions poller, and REST API are all working locally. Frontend, auth, alerting, and deployment are not built yet.

- [x] PostgreSQL schema (`repos`, `builds`, `status_history`) with foreign key relationships
- [x] Poller that pulls workflow runs from the GitHub Actions API and upserts them into the database
- [x] REST API: `GET /repos`, `POST /repos`, `GET /repos/:id/builds`, `GET /builds/:id`
- [ ] Auth
- [ ] Frontend dashboard
- [ ] Alerting on consecutive failures
- [ ] Deployment

## Tech Stack

- **Backend**: Python, FastAPI
- **Database**: PostgreSQL, `psycopg2`
- **Data source**: GitHub REST API (workflow runs)

## Schema

- **repos** — tracked repositories (`owner`, `repo_name`, `date_added`)
- **builds** — one row per GitHub Actions workflow run, linked to a repo, deduplicated on `github_run_id`
- **status_history** — status transitions over a build's lifecycle, linked to a build

## How to Run It Locally

### Prerequisites
- Python 3
- PostgreSQL (running locally)
- A [GitHub personal access token](https://github.com/settings/tokens) with read access to Actions

### Setup

```bash
git clone <this-repo>
cd ci_dashboard

# Create and activate a virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

Create a `.env` file in the project root:

```
GITHUB_TOKEN=your_github_token_here
```

Create the database and apply the schema:

```bash
createdb ci_dashboard
psql -d ci_dashboard -f db/schema.sql
```

### Run the poller

Fetches workflow runs for a given repo and stores them in the database:

```bash
python backend/poller.py
```

(Currently polls a hardcoded repo — see `backend/poller.py`.)

### Run the API server

```bash
uvicorn backend.main:app --reload
```

The API is available at `http://127.0.0.1:8000`, with interactive docs at `http://127.0.0.1:8000/docs`.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/repos` | List tracked repos |
| `POST` | `/repos` | Add a new repo to track (body: `{"owner": "...", "repo_name": "..."}`) |
| `GET` | `/repos/:id/builds` | Build history for a repo |
| `GET` | `/builds/:id` | Single build detail |
