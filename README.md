# AI Coding LinkedIn Agent

A FastAPI-based automation agent for generating, queuing, reviewing, and publishing LinkedIn posts for an **AI Coding Assistant / Vibe Coding** content calendar.

The project uses a 30-day content calendar, Gemini API for content generation, local JSON files for queue/history/notifications, and the LinkedIn API for publishing approved posts.

---

## Main Features

- 30-day AI coding content calendar
- Gemini-powered LinkedIn post generation
- Non-repeat content logic
- Local content queue
- Approval workflow before publishing
- LinkedIn API publishing
- Direct manual publishing endpoint
- Posted history tracking
- Notifications for duplicate/posted/queued content
- Optional C++ topic generator helper

---

## Project Structure

```text
ai-coding-linkedin-agent/
│
├── python_app/
│   ├── main.py
│   ├── calendar_loader.py
│   ├── content_state.py
│   ├── gemini_client.py
│   ├── linkedin_api.py
│   ├── post_generator.py
│   ├── scheduler.py
│   ├── requirements.txt
│   ├── .env.example
│   └── data/
│       └── content_calendar.md
│
├── cpp_tools/
│   └── topic_generator.cpp
│
├── docs/
│   ├── INSTALLATION.md
│   ├── CREDENTIALS.md
│   ├── STACK.md
│   ├── API_USAGE.md
│   └── SECURITY.md
│
├── .gitignore
└── README.md
```

---

## Quick Start

```powershell
cd C:\Users\janla\ai-coding-linkedin-agent\python_app
python -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\venv\Scripts\python.exe -m uvicorn main:app --reload
```

Open:

```text
http://127.0.0.1:8000/docs
```

---

## Basic Workflow

### 1. Queue content from the calendar

Use:

```text
POST /queue-day
```

Body:

```json
{
  "day": 1
}
```

### 2. View queued posts

Use:

```text
GET /queue
```

Copy the post ID you want to publish.

### 3. Approve the post

Use:

```text
POST /mark-approved/{post_id}
```

Example:

```text
POST /mark-approved/1
```

### 4. Publish the approved post

Use:

```text
POST /publish-approved/{post_id}
```

Example:

```text
POST /publish-approved/1
```

---

## Important Endpoint Difference

```text
/test-linkedin-post      = test only
/mark-posted/{id}        = local tracking only; does not post to LinkedIn
/publish-approved/{id}   = actually publishes to LinkedIn
/publish-direct          = posts manually pasted content directly
```

---

## Documentation

Read these files:

- `docs/INSTALLATION.md` — install and run setup
- `docs/CREDENTIALS.md` — Gemini and LinkedIn credentials setup
- `docs/STACK.md` — technology stack needed
- `docs/API_USAGE.md` — how to use every endpoint
- `docs/SECURITY.md` — how to keep credentials safe before GitHub push

---

## Safety Notes

Do not commit these files:

```text
.env
python_app/venv/
python_app/content_queue.json
python_app/posted_history.json
python_app/notifications.json
python_app/linkedin_oauth_state.json
```

Use `.env.example` for placeholder credentials.
