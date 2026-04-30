import os
import urllib.parse
import requests
from dotenv import load_dotenv

load_dotenv()

CLIENT_ID = os.getenv("LINKEDIN_CLIENT_ID")
CLIENT_SECRET = os.getenv("LINKEDIN_CLIENT_SECRET")
REDIRECT_URI = os.getenv("LINKEDIN_REDIRECT_URI")


def print_auth_url():
    scopes = [
        "openid",
        "profile",
        "w_member_social",
    ]

    params = {
        "response_type": "code",
        "client_id": CLIENT_ID,
        "redirect_uri": REDIRECT_URI,
        "scope": " ".join(scopes),
        "state": "secure_random_state_123",
    }

    auth_url = (
        "https://www.linkedin.com/oauth/v2/authorization?"
        + urllib.parse.urlencode(params)
    )

    print("\nOpen this URL in Chrome or Edge:\n")
    print(auth_url)


def extract_code_from_callback(callback_url: str) -> str:
    if callback_url.startswith("http"):
        parsed = urllib.parse.urlparse(callback_url)
        query = urllib.parse.parse_qs(parsed.query)
        code = query.get("code", [""])[0]

        if not code:
            raise ValueError("No code found in callback URL.")

        return code

    return callback_url.strip()


def exchange_code_for_token(code_or_callback_url: str):
    code = extract_code_from_callback(code_or_callback_url)

    token_url = "https://www.linkedin.com/oauth/v2/accessToken"

    data = {
        "grant_type": "authorization_code",
        "code": code,
        "redirect_uri": REDIRECT_URI,
        "client_id": CLIENT_ID,
        "client_secret": CLIENT_SECRET,
    }

    response = requests.post(token_url, data=data)

    if response.status_code != 200:
        print("Token error:")
        print(response.status_code)
        print(response.text)
        return None

    token_data = response.json()
    access_token = token_data.get("access_token")

    print("\nLINKEDIN_ACCESS_TOKEN:\n")
    print(access_token)

    return access_token


if __name__ == "__main__":
    print("1. Generate authorization URL")
    print("2. Exchange callback URL or code for access token")

    choice = input("Choose option: ").strip()

    if choice == "1":
        print_auth_url()

    elif choice == "2":
        value = input("Paste full callback URL or code here: ").strip()
        exchange_code_for_token(value)

    else:
        print("Invalid option.")