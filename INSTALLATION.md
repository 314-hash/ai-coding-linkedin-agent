# Installation Guide

This guide shows how to install and run the AI Coding LinkedIn Agent locally on Windows.

---

## 1. Requirements

Install these first:

- Python 3.12+
- Git
- A code editor such as VS Code or Notepad
- Optional: C++ compiler if you want to use `cpp_tools`

---

## 2. Open PowerShell

Go to your project folder:

```powershell
cd C:\Users\janla\ai-coding-linkedin-agent\python_app
```

---

## 3. Create Virtual Environment

```powershell
C:\Users\janla\AppData\Local\Programs\Python\Python312\python.exe -m venv venv
```

If your Python path is different, use:

```powershell
python -m venv venv
```

---

## 4. Install Dependencies

```powershell
.\venv\Scripts\python.exe -m pip install --upgrade pip
.\venv\Scripts\python.exe -m pip install -r requirements.txt
```

---

## 5. Create `.env`

Copy `.env.example` and rename it to `.env`.

```powershell
copy .env.example .env
```

Then open it:

```powershell
notepad .env
```

Add your real Gemini and LinkedIn credentials.

---

## 6. Add Content Calendar

Create this folder if missing:

```powershell
mkdir data
```

Create the calendar file:

```powershell
notepad data\content_calendar.md
```

Paste your 30-day content calendar there.

The format should look like this:

```markdown
## **Day 1**

1. **Frontend:** Build landing page using AI (HTML, CSS, Tailwind)
2. **Backend:** Create REST API with AI (Python Flask)
3. **Blockchain:** Simple wallet UI with AI (Web3.js)
```

---

## 7. Run the App

```powershell
.\venv\Scripts\python.exe -m uvicorn main:app --reload
```

Open:

```text
http://127.0.0.1:8000/docs
```

---

## 8. Stop the Server

Press:

```text
CTRL + C
```

---

## 9. Common Problems

### Problem: `No module named google`

Install Gemini SDK:

```powershell
.\venv\Scripts\python.exe -m pip install google-genai
```

### Problem: `.\venv\Scripts\python.exe not recognized`

You are probably in the wrong folder or `venv` was not created.

Run:

```powershell
dir
```

Check if `venv` exists.

### Problem: calendar file not found

Make sure this file exists:

```text
python_app/data/content_calendar.md
```

### Problem: publish endpoint missing

Restart server after editing `main.py`:

```powershell
CTRL + C
.\venv\Scripts\python.exe -m uvicorn main:app --reload
```
