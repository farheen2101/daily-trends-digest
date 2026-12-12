# Daily Tech Trends Digest Agent

An agent that reads 5 technology news RSS feeds every day and uses an AI model
to write a 5-bullet digest, with source links and a post idea a brand could
publish for each trend.

## How it works

1. **Fetch**: `fetch_feed` reads each of the 5 RSS feeds (TechCrunch, The Verge,
   Ars Technica, Wired, Hacker News) and collects the latest articles.
2. **Combine**: the script gathers titles, short summaries and links from all feeds.
3. **Synthesize**: the articles are sent to the AI model (gpt-oss-120b via Groq)
   with instructions to pick the 5 most important trends.
4. **Output**: the model returns 5 bullets, each with a summary, a source link and
   a social media post idea. The digest is printed and saved as `digest-YYYY-MM-DD.md`.

## Run it

```bash
pip install -r requirements.txt
set GROQ_API_KEY=your_key      # PowerShell: $env:GROQ_API_KEY="your_key"
python agent.py
```

## Sample output

See the generated `digest-*.md` file in this repo.
