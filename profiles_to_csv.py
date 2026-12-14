import csv
import json
import os
import sys
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

API_HOST = "twitter-api-search-tweets-followers-profiles.p.rapidapi.com"
BASE_URL = f"https://{API_HOST}"
USERNAMES = ["openai", "nasa", "github", "elonmusk", "sundarpichai"]
BATCH_SIZE = 20  # Up to 20 usernames per request.
OUTPUT_FILE = "profiles.csv"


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

    rows = []
    for start in range(0, len(USERNAMES), BATCH_SIZE):
        batch = USERNAMES[start:start + BATCH_SIZE]
        try:
            result = post(api_key, "/twitter/users", batch)
        except HTTPError as error:
            sys.exit(f"Request failed with HTTP {error.code}: {error.read().decode('utf-8', 'replace')[:300]}")
        except URLError as error:
            sys.exit(f"Network error: {error.reason}")

        for user in result.get("data") or []:
            rows.append({
                "user_id": user.get("userId"),
                "username": user.get("username"),
                "name": user.get("name"),
                "followers": user.get("followersCount"),
                "following": user.get("followingCount"),
                "tweets": user.get("statusesCount"),
                "created_at": user.get("createdAtDatetime"),
                "blue_verified": user.get("isBlueVerified"),
                "description": user.get("description"),
            })

    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=["user_id", "username", "name", "followers", "following",
                                                  "tweets", "created_at", "blue_verified", "description"])
        writer.writeheader()
        writer.writerows(rows)
    print(f"Saved {len(rows)} of {len(USERNAMES)} profiles to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
