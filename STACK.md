# Stack Requirements

This document explains the technologies used in the AI Coding LinkedIn Agent.

---

## Core Stack

| Tool | Purpose |
|---|---|
| Python | Main backend language |
| FastAPI | API server and Swagger docs |
| Uvicorn | Runs the FastAPI server |
| Pydantic | Request body validation |
| APScheduler | Daily content automation |
| python-dotenv | Loads `.env` credentials |
| requests | Sends LinkedIn API requests |
| google-genai | Sends prompts to Gemini API |
| JSON files | Local queue, history, and notifications |
| Markdown | Stores the 30-day content calendar |

---

## Optional Stack

| Tool | Purpose |
|---|---|
| C++ | Optional fast topic generator helper |
| g++ | Compiles the C++ helper |
| Git | Version control |
| GitHub | Repository hosting |

---

## Local Files Used as Storage

The project uses simple local JSON files instead of a database:

```text
content_queue.json       = generated posts waiting for review
posted_history.json      = posts already marked as posted
notifications.json       = app warnings and success messages
linkedin_oauth_state.json = optional OAuth state tracking
```

These files are local runtime data and should not be pushed to GitHub.

---

## Credentials File

```text
.env
```

Used for:

```text
Gemini API key
LinkedIn access token
LinkedIn client secret
LinkedIn author URN
```

Do not push `.env`.

---

## Recommended Python Version

Use:

```text
Python 3.12+
```

---

## Main Commands

Install packages:

```powershell
.\venv\Scripts\python.exe -m pip install -r requirements.txt
```

Run app:

```powershell
.\venv\Scripts\python.exe -m uvicorn main:app --reload
```

Open docs:

```text
http://127.0.0.1:8000/docs
```
