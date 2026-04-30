# Credentials Guide

This project uses two main credentials:

```text
1. Gemini API key
2. LinkedIn API token and author URN
```

All real credentials must be saved in `.env` and must never be pushed to GitHub.

---

## 1. `.env` Format

Create this file:

```text
python_app/.env
```

Use this structure:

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

## 2. Gemini API Key

Use Gemini API to generate better LinkedIn posts.

Add this to `.env`:

```env
GEMINI_API_KEY=your_real_gemini_key
GEMINI_MODEL=gemini-2.5-flash
GEMINI_FALLBACK_MODELS=gemini-2.5-flash,gemini-2.0-flash
```

If Gemini is overloaded or unavailable, the app uses fallback template content.

---

## 3. LinkedIn Credentials

LinkedIn needs:

```env
LINKEDIN_ACCESS_TOKEN=your_token
LINKEDIN_AUTHOR_URN=urn:li:person:your_person_id
```

For a personal LinkedIn profile, the author URN must look like:

```env
LINKEDIN_AUTHOR_URN=urn:li:person:jarbr-CNDa
```

For a company page, it would look like:

```env
LINKEDIN_AUTHOR_URN=urn:li:organization:123456789
```

Company page publishing needs extra LinkedIn permissions and page admin access.

---

## 4. OAuth Redirect URL

In your LinkedIn Developer App, add this redirect URL:

```text
http://localhost:8000/linkedin/callback
```

Your `.env` must match exactly:

```env
LINKEDIN_REDIRECT_URI=http://localhost:8000/linkedin/callback
```

No extra slash at the end.

---

## 5. Getting a LinkedIn Token

The project includes:

```text
GET /linkedin/callback
```

When LinkedIn redirects back to your local app, the callback saves:

```text
LINKEDIN_ACCESS_TOKEN
LINKEDIN_AUTHOR_URN
```

into `.env`.

After token generation, restart the server.

---

## 6. Test LinkedIn Connection

Use:

```text
POST /test-linkedin-post
```

If successful, response should contain:

```json
{
  "status_code": 201,
  "linkedin_post_urn": "urn:li:share:..."
}
```

That means LinkedIn posting works.

---

## 7. Important Security Rule

Never share or commit:

```text
LINKEDIN_ACCESS_TOKEN
LINKEDIN_CLIENT_SECRET
GEMINI_API_KEY
```

If you accidentally push credentials to GitHub, revoke and regenerate them immediately.
