# API Usage Guide

Open the API docs here:

```text
http://127.0.0.1:8000/docs
```

---

## Main Workflow

Use this order for real content:

```text
1. POST /queue-day
2. GET /queue
3. POST /mark-approved/{post_id}
4. POST /publish-approved/{post_id}
5. GET /posted-history
```

---

## 1. Home

```text
GET /
```

Checks if the app is running.

---

## 2. View Calendar

```text
GET /calendar
```

Reads:

```text
data/content_calendar.md
```

Returns all calendar days.

---

## 3. View One Day's Topics

```text
POST /day-posts
```

Body:

```json
{
  "day": 1
}
```

Shows the Frontend, Backend, and Blockchain topics for that day.

---

## 4. Generate Day Posts

```text
POST /generate-day-posts
```

Body:

```json
{
  "day": 1
}
```

Generates posts with Gemini but does not save them to queue.

Use this for preview.

---

## 5. Queue Day Posts

```text
POST /queue-day
```

Body:

```json
{
  "day": 1
}
```

Generates and saves 3 posts to `content_queue.json`.

The status starts as:

```text
pending_review
```

---

## 6. Queue Random Not-Posted Content

```text
POST /queue-random-not-posted
```

Finds one topic that is not posted and not queued, then queues it.

---

## 7. Queue Custom Topic

```text
POST /queue-custom
```

Body:

```json
{
  "day": 1,
  "category": "Frontend",
  "topic": "Build a responsive AI landing page with React and Tailwind"
}
```

Creates a custom post if it is not already queued or posted.

---

## 8. View Queue

```text
GET /queue
```

Shows posts waiting for review.

Look for:

```json
{
  "id": 1,
  "status": "pending_review",
  "post": "..."
}
```

Use the `id` for approval and publishing.

---

## 9. Approve Post

```text
POST /mark-approved/{post_id}
```

Example:

```text
POST /mark-approved/1
```

Changes status to:

```text
approved
```

---

## 10. Publish Approved Post

```text
POST /publish-approved/{post_id}
```

Example:

```text
POST /publish-approved/1
```

This is the real LinkedIn publishing endpoint.

The post must be approved first.

---

## 11. Mark Posted Locally

```text
POST /mark-posted/{post_id}
```

This does not publish to LinkedIn.

It only saves the post into local posted history.

Use it only if you manually posted the content yourself.

---

## 12. Publish Direct

```text
POST /publish-direct
```

Body:

```json
{
  "text": "Paste your ready-made LinkedIn post here."
}
```

This posts manually pasted content directly to LinkedIn.

---

## 13. Test LinkedIn Post

```text
POST /test-linkedin-post
```

Only use this to test LinkedIn API connection.

Do not use it for real content because it posts a test message.

---

## 14. View Posted History

```text
GET /posted-history
```

Shows posts already posted or marked as posted.

The non-repeat logic reads this file.

---

## 15. View Notifications

```text
GET /notifications
```

Shows system messages like:

```text
content already queued
content already posted
post published successfully
Gemini fallback used
```

---

## 16. Mark Notification Read

```text
POST /notifications/{notification_id}/read
```

Example:

```text
POST /notifications/1/read
```

---

## Quick Posting Example

```text
POST /queue-day        body: { "day": 1 }
GET /queue             find ID, example: 3
POST /mark-approved/3
POST /publish-approved/3
GET /posted-history
```
