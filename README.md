# F1 Fan Sentiment Analysis

Sentiment analysis of YouTube comments from the 2025 Canadian and Miami Grand Prix weekends. I originally tried Twitter and Reddit but both APIs were way too restrictive, so I switched to the YouTube Data API which gave me a much better volume of comments anyway.

Comments were pulled from the official F1 YouTube channel, covering practice, qualifying, sprint and the race itself for each weekend. Each comment gets scored by VADER and labelled positive, neutral or negative. The driver detection is keyword-based so you can see which drivers people were actually talking about and how the sentiment broke down for each of them.

The results are displayed in a dashboard built with vanilla HTML/CSS/JS. You can filter by race and see mention counts, average sentiment scores and the positive/neutral/negative split per driver.

## Data

| Race | Videos | Comments |
|------|--------|----------|
| 2025 Canadian GP | 6 | ~6,800 |
| 2025 Miami GP | 5 | ~4,400 |

## Tech

- Python + pandas for data collection and processing
- YouTube Data API v3 for comment scraping
- VADER (`vaderSentiment`) for sentiment scoring
- Vanilla HTML/CSS/JS for the dashboard

## Project structure

```
F1-Fan-Sentiment-Analysis/
├── collect_data.py               # pulls comments from YouTube API
├── sentiment_analysis.py         # scores each comment with VADER
├── driver_sentiment.py           # aggregates by driver per race
├── index.html                    # interactive dashboard
├── canadian_gp_comments.csv      # raw Canada comments
├── canadian_gp_sentiment.csv     # Canada comments + VADER scores
├── miami_gp_comments.csv         # raw Miami comments
├── miami_gp_sentiment.csv        # Miami comments + VADER scores
└── driver_sentiment.csv          # per-driver breakdown for both races
```

## Setup

```bash
git clone https://github.com/YanuJaij/F1-Fan-Sentiment-Analysis.git
cd F1-Fan-Sentiment-Analysis
pip install google-api-python-client vaderSentiment pandas python-dotenv
```

Create a `.env` file with your YouTube API key:
```
YOUTUBE_API_KEY=your_key_here
```

Then run in order:
```bash
python collect_data.py
python sentiment_analysis.py
python driver_sentiment.py
```

Open `index.html` in your browser to see the dashboard.

## Results

Antonelli was the most talked about driver by a significant margin in both races. Hamilton had the most consistently positive sentiment relative to his mention count. Albon was the only driver to end up net negative in Canada.

### Canadian GP

| Driver | Mentions | Avg Score |
|--------|----------|-----------|
| Antonelli | 2,161 | +0.198 |
| Russell | 1,369 | +0.123 |
| Hamilton | 1,145 | +0.262 |
| Verstappen | 223 | +0.187 |
| Albon | 74 | -0.127 |

### Miami GP

| Driver | Mentions | Avg Score |
|--------|----------|-----------|
| Antonelli | 915 | +0.185 |
| Hamilton | 570 | +0.168 |
| Leclerc | 379 | +0.031 |
| Verstappen | 326 | +0.143 |
| Russell | 301 | +0.159 |

## Limitations

VADER wasn't built for sports commentary so it struggles with sarcasm and F1-specific slang. On top of that, slang evolves constantly and VADER's lexicon likely hasn't kept up with how fans actually talk in 2025. Emojis are another gap - VADER can interpret some explicit ones but something like the goat emoji, used positively to mean "greatest of all time", gets missed entirely because the literal meaning doesn't carry the sentiment. Driver detection is also keyword-based which means a comment mentioning two drivers counts for both. Only two races were covered at a point mid-season, so the sentiment snapshot may not reflect how opinions shift as the championship develops.
