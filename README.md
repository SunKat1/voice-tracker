# Voice Tracker: API

[![Tests](https://github.com/SunKat1/voice-tracker/actions/workflows/tests.yml/badge.svg)](https://github.com/SunKat1/voice-tracker/actions/workflows/tests.yml)

A life tracker you talk to. Say or type what you did, for example "read for half an hour and did 3 sets of 20 pushups", and an LLM turns the phrase into structured entries in a database.

This repository is the backend. The web interface lives in [voice-tracker-web](https://github.com/SunKat1/voice-tracker-web). The interface is in English. Phrases and voice input work in English and Russian.

| Entries | Day summary |
|---|---|
| ![List of entries grouped by day](docs/home.png) | ![Day page with a summary written by the model](docs/day.png) |

![Weekly recap with minutes per day and by category](docs/week.png)

## Features

- **Phrase parsing.** One phrase can contain several activities. Plans, refusals and unsupported units are skipped.
- **Different units.** Time, repetitions, distance, pages, volume and steps. "Ran 10 km in an hour" is saved as both 10 km and 60 minutes.
- **Consistent categories.** The model sees existing categories, so "studied Python" and "spent an hour on Python" end up in the same one.
- **Day page.** Days follow the user's time zone, including daylight saving time changes.
- **Streaming day summary.** The text appears word by word and can be stopped. Totals are calculated in code, the model only writes the text.
- **Weekly recap.** Minutes per day and per category for the last seven days. Kilometers, pages, liters, steps and repetitions are listed separately.
- **Clear errors.** Model failures become 502 or 503 responses, and the interface offers a retry.

## How it works

```mermaid
flowchart LR
    U[Voice or text] --> W[Next.js]
    W -->|phrase| A[FastAPI]
    A -->|existing categories| G[Gemini]
    G -->|structured JSON| A
    A -->|validated entries| D[(PostgreSQL)]
    D -->|daily totals| A
    A -->|streamed summary| W
```

**Stack:** Python, FastAPI, SQLAlchemy, Alembic, PostgreSQL, Gemini, pytest, Docker, GitHub Actions.

## Quick start

You need [Docker](https://docs.docker.com/get-started/get-docker/) and a free [Gemini API key](https://aistudio.google.com/apikey).

```bash
git clone https://github.com/SunKat1/voice-tracker.git
cd voice-tracker
cp .env.example .env
```

Open `.env` and set `AI_API_KEY`. The other values are not used by Docker. Then run:

```bash
docker compose up --build
```

The API is at http://localhost:8000, interactive docs are at http://localhost:8000/docs. Next, start the [web interface](https://github.com/SunKat1/voice-tracker-web#quick-start).

Entries are kept between restarts. To delete them, run `docker compose down --volumes`.

<details>
<summary>Run without Docker</summary>

You need Python 3.14 and PostgreSQL. Create a user and a database in `psql` as an administrator:

```sql
CREATE ROLE voice_tracker LOGIN PASSWORD 'YOUR_PASSWORD';
CREATE DATABASE voice_tracker OWNER voice_tracker;
```

Clone the repository and create `.env` as above, then set both `AI_API_KEY` and the password in `DATABASE_URL`. On Linux or macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
alembic upgrade head
uvicorn main:app --reload
```

</details>

## API

| Method | Path | Description |
|---|---|---|
| `POST` | `/ai_entries` | Parse a phrase and save the entries |
| `POST` | `/entries` | Save one entry without the model |
| `GET` | `/entries` | List entries, filter by `category` or by `date` and `tz` |
| `GET` | `/summary` | Stream a summary of the day, takes `date` and `tz` |
| `GET` | `/week` | Totals for the last seven days, takes `tz` |
| `GET` | `/health` | Health check |

## Tests

```bash
pytest
```

Tests need neither a database nor a real API key, but the settings from `.env` must be present. On every push GitHub Actions runs them, builds the Docker image, saves an entry and reads it back.

## Evaluating the model

```bash
python -m evals.run_eval
```

The eval sends 42 phrases in Russian and English to the real model and compares activities, numbers, units and category names. It takes about three minutes on the free tier.

| Run | Numbers and units | Including category |
|---|---|---|
| First prompt, 30 phrases | 28/30 | 23/30 |
| Current prompt, 42 phrases | 42/42 | 42/42 |

The prompt was improved on these same phrases and model answers can vary between runs, so real-world accuracy may be lower.

## Limitations

- There are no user accounts, so run it locally and do not expose it to the internet.
- The free Gemini tier has request limits, and phrases are sent to Google.

## License

[MIT](LICENSE)
