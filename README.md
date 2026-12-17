# Twitter API Python examples

Small Python scripts that read public X (Twitter) data and save it to CSV or Markdown. They:

- search tweets with X advanced search operators
- export a user's followers
- look up profiles in bulk
- save X articles as Markdown

The scripts use the [Twitter API — Search Tweets, Followers & Profiles](https://rapidapi.com/yeahjjyy/api/twitter-api-search-tweets-followers-profiles) on RapidAPI. You don't need an X account, login or cookies, and every script uses only the Python 3 standard library, so there is nothing to install.

| Script | What it does | Endpoint |
| --- | --- | --- |
| [`search_tweets_to_csv.py`](search_tweets_to_csv.py) | Searches tweets (`from:`, `since:`, `min_faves:`, `lang:` …) and saves text, author, likes, retweets, replies, views and links to `tweets.csv` | `search_tweets` |
| [`followers_to_csv.py`](followers_to_csv.py) | Exports an account's followers with their follower, following and tweet counts, Blue status and bio to `followers.csv` | `get_user_followers` |
| [`profiles_to_csv.py`](profiles_to_csv.py) | Looks up a list of usernames, 20 per request, and saves counts, join date, verification and bio to `profiles.csv` | `get_user_profiles` |
| [`article_to_markdown.py`](article_to_markdown.py) | Downloads an X article (long-form post) as a Markdown file | `get_article_markdown` |

## Quick start

1. Subscribe on the [pricing page](https://rapidapi.com/yeahjjyy/api/twitter-api-search-tweets-followers-profiles/pricing). The free BASIC plan includes 100 requests and 20 searches a month, which is enough to try every script. Check the pricing page for current limits.
2. Copy your key from the `X-RapidAPI-Key` header in the [playground](https://rapidapi.com/yeahjjyy/api/twitter-api-search-tweets-followers-profiles/playground/search_tweets).
3. Run a script:

```bash
export RAPIDAPI_KEY="your-key-here"
python3 search_tweets_to_csv.py
```

```
Page 1: 20 tweets
Page 2: 20 tweets
Page 3: 20 tweets
Saved 60 tweets to tweets.csv
```

Each script has its settings at the top (`QUERY`, `USERNAME`, `USERNAMES`, `TWEET_ID`, `MAX_PAGES`). Every page or batch is one request, so set `MAX_PAGES` to fit your plan before running a large export.

Keep the key in an environment variable. Don't commit it or show it in screenshots.

## Step-by-step tutorials

- [Search tweets with the Twitter API in Python and export them to CSV](https://rapidapi.com/yeahjjyy/api/twitter-api-search-tweets-followers-profiles/tutorials/search-tweets-with-the-twitter-api-in-python-and-export-them-to-csv)
- [Export Twitter followers to CSV with Python](https://rapidapi.com/yeahjjyy/api/twitter-api-search-tweets-followers-profiles/tutorials/export-twitter-followers-to-csv-with-python)
- [Look up Twitter user profiles in bulk with Python](https://rapidapi.com/yeahjjyy/api/twitter-api-search-tweets-followers-profiles/tutorials/look-up-twitter-user-profiles-in-bulk-with-python)
- [Save X (Twitter) articles as Markdown with Python](https://rapidapi.com/yeahjjyy/api/twitter-api-search-tweets-followers-profiles/tutorials/save-x-(twitter)-articles-as-markdown-with-python)

## More endpoints & direct API guides

The same API also reads following lists, verified followers, user timelines, tweet replies, quote tweets, retweeters, threads, lists, communities and trending topics. See the [RapidAPI listing](https://rapidapi.com/yeahjjyy/api/twitter-api-search-tweets-followers-profiles) for the RapidAPI playground, or use [TwexAPI](https://twexapi.io) directly with pay-as-you-go Credits (20,000 free Credits on signup):

- [Twitter Search API](https://twexapi.io/twitter-search-api) — search posts by keyword, hashtag or Unix date range (`~$0.15` per 1,000 results)
- [Twitter Followers API](https://twexapi.io/twitter-followers-api) — export followers and following lists as JSON/CSV (`~$0.05` per 1,000 profiles)
- [Twitter Scraper API](https://twexapi.io/twitter-scraper) & [Tweepy Alternative Guide](https://twexapi.io/tweepy-alternative) — endpoint reference, Python migration examples and per-1,000 pricing
- [twitterapi.io vs TwexAPI](https://twexapi.io/compare/twitterapi-io-vs-twexapi) & [X API Pricing Calculator](https://twexapi.io/x-api-pricing) — compare monthly workloads against official X API and third-party providers

## License

[MIT](LICENSE)
