import os
import re
import sys
from datetime import date

import feedparser
from groq import Groq

sys.stdout.reconfigure(encoding="utf-8")

client = Groq()  # reads GROQ_API_KEY from the environment
MODEL = "openai/gpt-oss-120b"

# Industry: Technology. Five RSS sources.
FEEDS = {
    "TechCrunch": "https://techcrunch.com/feed/",
    "The Verge": "https://www.theverge.com/rss/index.xml",
    "Ars Technica": "https://feeds.arstechnica.com/arstechnica/index",
    "Wired": "https://www.wired.com/feed/rss",
    "Hacker News": "https://hnrss.org/frontpage",
}


def clean(text):
    """Remove HTML tags and extra spaces."""
    text = re.sub(r"<[^>]+>", " ", text or "")
    return re.sub(r"\s+", " ", text).strip()


# Step 1: tool that reads one RSS feed
def fetch_feed(name, url, limit=4):
    feed = feedparser.parse(url)
    items = []
    for entry in feed.entries[:limit]:
        items.append({
            "source": name,
            "title": clean(entry.get("title")),
            "summary": clean(entry.get("summary"))[:300],
            "link": entry.get("link", ""),
        })
    return items


# Step 2: collect articles from all feeds
def collect_articles():
    articles = []
    for name, url in FEEDS.items():
        try:
            items = fetch_feed(name, url)
            print(f"[Fetched] {name}: {len(items)} articles")
            articles.extend(items)
        except Exception as error:
            print(f"[Skipped] {name}: {error}")
    return articles


# Step 3: ask the AI to write the digest
def write_digest(articles):
    article_text = "\n".join(
        f"- [{a['source']}] {a['title']} | {a['summary']} | {a['link']}"
        for a in articles
    )
    prompt = f"""You are a social media strategist for a technology brand.
Below are today's articles from five tech news sources.

Write a daily digest with exactly 5 bullets covering the most important trends.
For each bullet include:
1. A one or two sentence summary of the trend
2. The source link (use only links from the list below)
3. One post idea a brand could publish about it

Use clean markdown. Do not invent facts or links.

Articles:
{article_text}
"""
    response = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
    )
    return response.choices[0].message.content


def main():
    articles = collect_articles()
    if not articles:
        print("No articles fetched. Check your internet connection.")
        return

    digest = write_digest(articles)
    heading = f"# Daily Tech Trends Digest - {date.today()}\n\n"

    filename = f"digest-{date.today()}.md"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(heading + digest)

    print("\n" + heading + digest)
    print(f"\nSaved to {filename}")


if __name__ == "__main__":
    main()
