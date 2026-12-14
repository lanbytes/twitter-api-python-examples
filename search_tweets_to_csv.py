import csv
import json
import os
import sys
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

API_HOST = "twitter-api-search-tweets-followers-profiles.p.rapidapi.com"
BASE_URL = f"https://{API_HOST}"
QUERY = "openai lang:en"  # Any X advanced search query: from:, since:, min_faves:, filter:links ...
SORT_BY = "Latest"  # or "Top"
MAX_PAGES = 3  # Each page is one search request (about 20 tweets).
OUTPUT_FILE = "tweets.csv"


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
        payload = {"searchTerms": [QUERY], "sortBy": SORT_BY}
        if cursor:
            payload["next_cursor"] = cursor
        try:
            result = post(api_key, "/twitter/advanced_search/page", payload)
        except HTTPError as error:
            sys.exit(f"Request failed with HTTP {error.code}: {error.read().decode('utf-8', 'replace')[:300]}")
        except URLError as error:
            sys.exit(f"Network error: {error.reason}")

        tweets = result.get("data") or []
        for tweet in tweets:
            user = tweet.get("user") or {}
            screen_name = user.get("screen_name", "")
            rows.append({
                "tweet_id": tweet.get("tweet_id"),
                "created_at": tweet.get("created_at_datetime"),
                "author": screen_name,
                "text": tweet.get("full_text") or tweet.get("text", ""),
                "likes": tweet.get("favorite_count"),
                "retweets": tweet.get("retweet_count"),
                "replies": tweet.get("reply_count"),
                "views": tweet.get("view_count"),
                "url": f"https://x.com/{screen_name}/status/{tweet.get('tweet_id')}",
            })
        print(f"Page {page}: {len(tweets)} tweets")

        cursor = result.get("next_cursor")
        if not result.get("has_next_page") or not cursor or not tweets:
            break

    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=["tweet_id", "created_at", "author", "text",
                                                  "likes", "retweets", "replies", "views", "url"])
        writer.writeheader()
        writer.writerows(rows)
    print(f"Saved {len(rows)} tweets to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
