import os
import requests
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("LINKEDIN_ACCESS_TOKEN")

if not TOKEN:
    raise ValueError("Missing LINKEDIN_ACCESS_TOKEN in .env")

headers = {
    "Authorization": f"Bearer {TOKEN}"
}

response = requests.get(
    "https://api.linkedin.com/v2/userinfo",
    headers=headers
)

print("Status:", response.status_code)
print("Response:", response.text)

if response.status_code == 200:
    data = response.json()
    person_id = data.get("sub")

    if person_id:
        print("\nUse this in your .env:\n")
        print(f"LINKEDIN_AUTHOR_URN=urn:li:person:{person_id}")
    else:
        print("No 'sub' field found. Regenerate token with openid and profile scopes.")
else:
    print("\nCould not get user info.")
    print("Your token may not include openid/profile scopes.")