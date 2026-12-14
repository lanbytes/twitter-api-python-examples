import os
import sys
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

API_HOST = "twitter-api-search-tweets-followers-profiles.p.rapidapi.com"
BASE_URL = f"https://{API_HOST}"
TWEET_ID = "2131002891553186091"  # The ID of the post that contains the X article


def make_headers(api_key):
    return {
        "X-RapidAPI-Key": api_key,
        "X-RapidAPI-Host": API_HOST,
    }


def main():
    api_key = os.environ.get("RAPIDAPI_KEY")
    if not api_key:
        sys.exit("Set the RAPIDAPI_KEY environment variable first.")

    request = Request(f"{BASE_URL}/x/article/{TWEET_ID}/markdown", headers=make_headers(api_key))
    try:
        with urlopen(request, timeout=90) as response:
            markdown = response.read().decode("utf-8")
    except HTTPError as error:
        sys.exit(f"Request failed with HTTP {error.code}: {error.read().decode('utf-8', 'replace')[:300]}")
    except URLError as error:
        sys.exit(f"Network error: {error.reason}")

    output_file = f"article_{TWEET_ID}.md"
    with open(output_file, "w", encoding="utf-8") as file:
        file.write(markdown)
    title = markdown.strip().splitlines()[0] if markdown.strip() else "(empty)"
    print(f"Saved {len(markdown)} characters to {output_file}")
    print(f"Title: {title}")


if __name__ == "__main__":
    main()
