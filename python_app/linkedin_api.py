import os
import requests
from dotenv import load_dotenv

load_dotenv()

LINKEDIN_ACCESS_TOKEN = os.getenv("LINKEDIN_ACCESS_TOKEN")
LINKEDIN_AUTHOR_URN = os.getenv("LINKEDIN_AUTHOR_URN")
LINKEDIN_VERSION = os.getenv("LINKEDIN_VERSION", "202604")


def publish_linkedin_post(text: str):
    if not LINKEDIN_ACCESS_TOKEN:
        raise ValueError("Missing LINKEDIN_ACCESS_TOKEN in .env")

    if not LINKEDIN_AUTHOR_URN:
        raise ValueError("Missing LINKEDIN_AUTHOR_URN in .env")

    url = "https://api.linkedin.com/rest/posts"

    headers = {
        "Authorization": f"Bearer {LINKEDIN_ACCESS_TOKEN}",
        "Linkedin-Version": LINKEDIN_VERSION,
        "X-Restli-Protocol-Version": "2.0.0",
        "Content-Type": "application/json",
    }

    payload = {
        "author": LINKEDIN_AUTHOR_URN,
        "commentary": text,
        "visibility": "PUBLIC",
        "distribution": {
            "feedDistribution": "MAIN_FEED",
            "targetEntities": [],
            "thirdPartyDistributionChannels": []
        },
        "lifecycleState": "PUBLISHED",
        "isReshareDisabledByAuthor": False
    }

    response = requests.post(url, headers=headers, json=payload)

    result = {
        "status_code": response.status_code,
        "linkedin_post_urn": response.headers.get("x-restli-id"),
        "response_text": response.text,
        "response_headers": {
            "x-restli-id": response.headers.get("x-restli-id"),
            "x-li-request-id": response.headers.get("x-li-request-id"),
        }
    }

    if response.status_code not in [200, 201]:
        raise Exception(result)

    return result