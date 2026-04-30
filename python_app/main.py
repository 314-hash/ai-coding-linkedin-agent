from datetime import datetime
import os
import requests
from pathlib import Path

from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel
from dotenv import load_dotenv, set_key

from calendar_loader import get_all_calendar, get_day_posts
from post_generator import generate_post_from_calendar_item
from scheduler import (
    start_scheduler,
    queue_posts_for_day,
    queue_random_not_posted_content,
    queue_single_content,
)
from content_state import (
    load_queue,
    save_queue,
    load_posted_history,
    load_notifications,
    mark_notification_read,
    add_to_posted_history,
    add_notification,
)
from linkedin_api import publish_linkedin_post


load_dotenv()

ENV_PATH = Path(__file__).parent / ".env"


app = FastAPI(
    title="AI Coding Content Calendar Agent",
    description="Automates a 30-day AI coding assistant content calendar with Gemini, non-repeat logic, and LinkedIn publishing.",
    version="3.0.0"
)


class DayRequest(BaseModel):
    day: int


class CustomPostRequest(BaseModel):
    day: int
    category: str
    topic: str


class DirectPostRequest(BaseModel):
    text: str


@app.on_event("startup")
def startup_event():
    start_scheduler()


@app.get("/")
def home():
    return {
        "message": "AI Coding Content Calendar Agent is running",
        "docs": "http://127.0.0.1:8000/docs",
        "daily_automation": "Queues non-repeated posts every day at 9:00 AM"
    }


@app.get("/calendar")
def view_calendar():
    try:
        return {
            "calendar": get_all_calendar()
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/day-posts")
def view_day_posts(request: DayRequest):
    try:
        posts = get_day_posts(request.day)

        return {
            "day": request.day,
            "posts": posts
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/generate-day-posts")
def generate_day_posts(request: DayRequest):
    try:
        day_posts = get_day_posts(request.day)
        generated = []

        for item in day_posts:
            post = generate_post_from_calendar_item(item, request.day)

            generated.append({
                "day": request.day,
                "category": item["category"],
                "topic": item["topic"],
                "post": post
            })

        return {
            "day": request.day,
            "generated_posts": generated
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/queue-day")
def queue_day(request: DayRequest):
    try:
        results = queue_posts_for_day(request.day)

        return {
            "message": f"Checked Day {request.day}. Non-repeated content queued. Repeated content skipped/replaced.",
            "results": results
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/queue-random-not-posted")
def queue_random_not_posted():
    try:
        result = queue_random_not_posted_content()

        return {
            "message": "Random not-posted content checked.",
            "result": result
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/queue-custom")
def queue_custom(request: CustomPostRequest):
    try:
        result = queue_single_content(
            day=request.day,
            category=request.category,
            topic=request.topic
        )

        return {
            "message": "Custom content checked and queued if not repeated.",
            "result": result
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/queue")
def view_queue():
    return {
        "queue": load_queue()
    }


@app.get("/posted-history")
def view_posted_history():
    return {
        "posted_history": load_posted_history()
    }


@app.get("/notifications")
def view_notifications():
    return {
        "notifications": load_notifications()
    }


@app.post("/notifications/{notification_id}/read")
def mark_read(notification_id: int):
    notification = mark_notification_read(notification_id)

    if not notification:
        raise HTTPException(status_code=404, detail="Notification not found")

    return {
        "message": "Notification marked as read",
        "notification": notification
    }


@app.post("/mark-approved/{post_id}")
def mark_approved(post_id: int):
    queue = load_queue()

    for item in queue:
        if item["id"] == post_id:
            item["status"] = "approved"
            save_queue(queue)

            add_notification(
                message=f"Post ID {post_id} was approved.",
                level="success"
            )

            return {
                "message": "Post marked as approved",
                "post": item
            }

    raise HTTPException(status_code=404, detail="Post not found")


@app.post("/mark-posted/{post_id}")
def mark_posted(post_id: int):
    """
    This only marks a post as posted locally.
    It does NOT publish to LinkedIn.
    Use /publish-approved/{post_id} to actually post to LinkedIn.
    """

    queue = load_queue()

    for item in queue:
        if item["id"] == post_id:
            item["status"] = "posted"
            posted_item = add_to_posted_history(item)
            save_queue(queue)

            add_notification(
                message=f"Post ID {post_id} was marked as posted locally. This did not publish to LinkedIn.",
                level="success"
            )

            return {
                "message": "Post marked as posted locally and saved to posted history. This does NOT publish to LinkedIn.",
                "post": item,
                "posted_history_item": posted_item
            }

    raise HTTPException(status_code=404, detail="Post not found")


@app.post("/publish-approved/{post_id}")
def publish_approved(post_id: int):
    """
    This is the real LinkedIn publishing endpoint.
    The post must first be approved using /mark-approved/{post_id}.
    """

    queue = load_queue()

    for item in queue:
        if item["id"] == post_id:
            if item["status"] != "approved":
                raise HTTPException(
                    status_code=400,
                    detail="Post must be approved before publishing. Use /mark-approved/{post_id} first."
                )

            try:
                result = publish_linkedin_post(item["post"])

            except Exception as e:
                raise HTTPException(
                    status_code=500,
                    detail=f"LinkedIn publishing failed: {str(e)}"
                )

            item["status"] = "posted"
            posted_item = add_to_posted_history(item)
            save_queue(queue)

            add_notification(
                message=f"Post ID {post_id} was published to LinkedIn.",
                level="success"
            )

            return {
                "message": "Post sent to LinkedIn and saved to posted history.",
                "publish_result": result,
                "posted_history_item": posted_item
            }

    raise HTTPException(status_code=404, detail="Post not found")


@app.post("/publish-direct")
def publish_direct(request: DirectPostRequest):
    """
    Use this when you want to paste already-written content and publish it directly.
    """

    try:
        result = publish_linkedin_post(request.text)

        add_notification(
            message="Direct post was published to LinkedIn.",
            level="success"
        )

        return {
            "message": "Direct content posted to LinkedIn.",
            "post": request.text,
            "result": result
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Direct LinkedIn publishing failed: {str(e)}"
        )


@app.post("/test-linkedin-post")
def test_linkedin_post():
    """
    This endpoint is only for testing LinkedIn API connection.
    Do not use this for real calendar content.
    """

    try:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        test_post = f"""Testing my AI coding content automation system.

This is a unique LinkedIn API test post.

Time: {timestamp}

#AICoding #LinkedInAutomation #PythonAutomation"""

        result = publish_linkedin_post(test_post)

        return {
            "message": "Test post request sent to LinkedIn.",
            "post": test_post,
            "result": result
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"LinkedIn test publishing failed: {str(e)}"
        )


@app.get("/linkedin/callback")
def linkedin_callback(
    code: str = Query(...),
    state: str = Query(default="")
):
    """
    Optional LinkedIn OAuth callback.
    Use this when generating a new LinkedIn access token.
    """

    client_id = os.getenv("LINKEDIN_CLIENT_ID")
    client_secret = os.getenv("LINKEDIN_CLIENT_SECRET")
    redirect_uri = os.getenv("LINKEDIN_REDIRECT_URI")

    if not client_id or not client_secret or not redirect_uri:
        raise HTTPException(
            status_code=500,
            detail="Missing LINKEDIN_CLIENT_ID, LINKEDIN_CLIENT_SECRET, or LINKEDIN_REDIRECT_URI in .env"
        )

    token_response = requests.post(
        "https://www.linkedin.com/oauth/v2/accessToken",
        data={
            "grant_type": "authorization_code",
            "code": code,
            "redirect_uri": redirect_uri,
            "client_id": client_id,
            "client_secret": client_secret,
        }
    )

    if token_response.status_code != 200:
        raise HTTPException(
            status_code=500,
            detail=f"LinkedIn token error: {token_response.status_code} - {token_response.text}"
        )

    token_data = token_response.json()
    access_token = token_data.get("access_token")

    if not access_token:
        raise HTTPException(
            status_code=500,
            detail="No access token returned by LinkedIn."
        )

    set_key(str(ENV_PATH), "LINKEDIN_ACCESS_TOKEN", access_token)

    user_response = requests.get(
        "https://api.linkedin.com/v2/userinfo",
        headers={
            "Authorization": f"Bearer {access_token}"
        }
    )

    author_urn = None

    if user_response.status_code == 200:
        user_data = user_response.json()
        person_id = user_data.get("sub")

        if person_id:
            author_urn = f"urn:li:person:{person_id}"
            set_key(str(ENV_PATH), "LINKEDIN_AUTHOR_URN", author_urn)

    return {
        "message": "LinkedIn token saved successfully.",
        "state": state,
        "author_urn": author_urn,
        "next_step": "Restart server, then test publishing from /docs."
    }