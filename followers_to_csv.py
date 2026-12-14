import csv
import json
import os
import sys
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

API_HOST = "twitter-api-search-tweets-followers-profiles.p.rapidapi.com"
BASE_URL = f"https://{API_HOST}"
USERNAME = "openai"
PAGE_SIZE = 100  # 10 to 100 users per page
MAX_PAGES = 3  # Each page is one request.
OUTPUT_FILE = "followers.csv"


def make_headers(api_key):
    return {
        "Content-Type": "application/json",
        "X-RapidAPI-Key": api_key,
        "X-RapidAPI-Host": API_HOST,
    }


def post(api_key, path, payload):
    request = Request(BASE_URL + path, data=json.dumps(payload).encode("utf-8"),
                      headers=make_headers(api_key), method="POST")
    with urlopen(request, timeout=90) as response:
        return json.loads(response.read().decode("utf-8"))


def main():
    api_key = os.environ.get("RAPIDAPI_KEY")
    if not api_key:
        sys.exit("Set the RAPIDAPI_KEY environment variable first.")

    rows, cursor = [], None
    for page in range(1, MAX_PAGES + 1):
        payload = {"username": USERNAME, "count": PAGE_SIZE}
        if cursor:
            payload["cursor"] = cursor
        try:
            result = post(api_key, "/v3/twitter/users/followers", payload)
        except HTTPError as error:
            sys.exit(f"Request failed with HTTP {error.code}: {error.read().decode('utf-8', 'replace')[:300]}")
        except URLError as error:
            sys.exit(f"Network error: {error.reason}")

        data = result.get("data") or {}
        users = data.get("users") or []
        for user in users:
            rows.append({
                "user_id": user.get("userId"),
                "username": user.get("username"),
                "name": user.get("name"),
                "followers": user.get("followersCount"),
                "following": user.get("followingCount"),
                "tweets": user.get("statusesCount"),
                "blue_verified": user.get("isBlueVerified"),
                "created_at": user.get("createdAtDatetime"),
                "location": user.get("location"),
                "description": user.get("description"),
            })
        print(f"Page {page}: {len(users)} followers")

        cursor = data.get("next_cursor")
        if not data.get("has_next_page") or not cursor or not users:
            break

    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=["user_id", "username", "name", "followers", "following", "tweets",
                                                  "blue_verified", "created_at", "location", "description"])
        writer.writeheader()
        writer.writerows(rows)
    print(f"Saved {len(rows)} followers of @{USERNAME} to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
