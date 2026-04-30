# Security Guide Before GitHub Push

This project uses private credentials. You must protect them before publishing your code to GitHub.

---

## 1. Never Push These Files

Do not commit:

```text
.env
python_app/.env
python_app/venv/
python_app/content_queue.json
python_app/posted_history.json
python_app/notifications.json
python_app/linkedin_oauth_state.json
```

---

## 2. Recommended `.gitignore`

Create `.gitignore` in the project root:

```gitignore
# Secrets
.env
.env.*
!.env.example

# Python virtual environments
venv/
.venv/
python_app/venv/
python_app/.venv/

# Python cache
__pycache__/
*.pyc
*.pyo
*.pyd
.pytest_cache/
.mypy_cache/

# Local app data
content_queue.json
posted_history.json
notifications.json
linkedin_oauth_state.json
python_app/content_queue.json
python_app/posted_history.json
python_app/notifications.json
python_app/linkedin_oauth_state.json

# Logs
*.log

# OS files
.DS_Store
Thumbs.db

# Node / frontend
node_modules/
dist/
build/
```

---

## 3. Safe `.env.example`

Push this file instead of `.env`:

```env
GEMINI_API_KEY=your_gemini_api_key_here
GEMINI_MODEL=gemini-2.5-flash
GEMINI_FALLBACK_MODELS=gemini-2.5-flash,gemini-2.0-flash

LINKEDIN_CLIENT_ID=your_linkedin_client_id_here
LINKEDIN_CLIENT_SECRET=your_linkedin_client_secret_here
LINKEDIN_REDIRECT_URI=http://localhost:8000/linkedin/callback

LINKEDIN_ACCESS_TOKEN=your_linkedin_access_token_here
LINKEDIN_AUTHOR_URN=urn:li:person:your_person_id_here
LINKEDIN_VERSION=202604
```

---

## 4. Check Ignored Files

Run from project root:

```powershell
git check-ignore -v python_app/.env
git check-ignore -v python_app/venv/
git check-ignore -v python_app/content_queue.json
git check-ignore -v python_app/posted_history.json
git check-ignore -v python_app/notifications.json
```

If Git returns a `.gitignore` rule, the file is ignored.

---

## 5. Check Git Status Before Push

```powershell
git status
```

You should not see:

```text
python_app/.env
python_app/venv/
python_app/content_queue.json
python_app/posted_history.json
python_app/notifications.json
```

---

## 6. If `.env` Was Already Added

Remove it from Git tracking:

```powershell
git rm --cached python_app/.env
```

Then commit:

```powershell
git add .gitignore python_app/.env.example
git commit -m "Protect secrets and add env example"
```

---

## 7. Search for Secrets

Run:

```powershell
git grep -n "GEMINI_API_KEY"
git grep -n "LINKEDIN_ACCESS_TOKEN"
git grep -n "LINKEDIN_CLIENT_SECRET"
```

If real keys appear, remove them before pushing.

Placeholders in `.env.example` are okay.

---

## 8. If You Accidentally Push Secrets

Immediately:

```text
1. Revoke the Gemini API key
2. Regenerate LinkedIn client secret
3. Regenerate LinkedIn access token
4. Remove secret history if needed
```

Never rely on deleting the file only. If the key was pushed, treat it as exposed.
