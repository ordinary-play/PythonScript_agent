import requests
import feedparser
from agent import config

# ✅ Fetch from NewsAPI
def fetch_newsapi_trends():
    url = f"https://newsapi.org/v2/top-headlines?country=in&apiKey={config.NEWS_API_KEY}"
    try:
        response = requests.get(url)
        data = response.json()
        return [a["title"] for a in data.get("articles", [])]
    except Exception as e:
        return [f"NewsAPI error: {e}"]

# ✅ Fetch from Reddit
def fetch_reddit_trends():
    url = "https://www.reddit.com/r/technology/top.json?limit=10"
    headers = {"User-Agent": config.REDDIT_USER_AGENT}
    try:
        res = requests.get(url, headers=headers)
        posts = res.json()["data"]["children"]
        return [p["data"]["title"] for p in posts]
    except Exception as e:
        return [f"Reddit error: {e}"]

# ✅ Fetch from Google News RSS
def fetch_google_rss():
    feed = feedparser.parse("https://news.google.com/rss?hl=en-IN&gl=IN&ceid=IN:en")
    return [entry.title for entry in feed.entries[:10]]

# ✅ Merge and filter topics
def fetch_all_trends():
    sources = [fetch_newsapi_trends(), fetch_reddit_trends(), fetch_google_rss()]
    topics = [t for source in sources for t in source if not t.startswith("Error")]
    # Only keep topics that appear in 2+ sources
    final = [t for t in set(topics) if sum(t in s for s in sources) >= 2]
    return final if final else topics[:10]
