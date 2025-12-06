import feedparser
from flask import Flask, render_template
import time
from datetime import datetime

app = Flask(__name__)

LIVE_SCORES_URL = "https://static.cricinfo.com/rss/livescores.xml"
PAKISTAN_NEWS_URL = "https://www.espncricinfo.com/rss/content/story/feeds/7.xml"

PAKISTAN_FLAG_URL = "https://www.publicdomainpictures.net/pictures/30000/nahled/pakistan-flag.jpg"
DEFAULT_NEWS_IMAGE_URL = "https://via.placeholder.com/150" # Placeholder image

INTERNATIONAL_TEAMS = [
    'Afghanistan', 'Australia', 'Bangladesh', 'England', 'India', 'Ireland', 
    'New Zealand', 'Pakistan', 'South Africa', 'Sri Lanka', 'West Indies', 
    'Zimbabwe', 'Netherlands', 'Scotland', 'UAE', 'Nepal', 'Oman', 'Namibia',
    'USA', 'Canada', 'Kenya', 'Hong Kong', 'P.N.G.'
]

def is_international_match(title):
    """
    Checks if a match is international based on the title.
    A match is considered international if at least one of the participating
    teams is in our list of international teams. This is a simple heuristic.
    """
    return any(team.lower() in title.lower() for team in INTERNATIONAL_TEAMS)

def get_live_scores():
    """
    Fetches and parses live cricket scores, filtering for international matches.
    """
    scores_feed = feedparser.parse(LIVE_SCORES_URL)
    filtered_scores = []

    for entry in scores_feed.entries:
        if is_international_match(entry.title):
            # Prioritize Pakistan matches by putting them at the beginning of the list
            if 'pakistan' in entry.title.lower():
                filtered_scores.insert(0, {
                    'title': entry.title,
                    'link': entry.link,
                    'description': entry.description
                })
            else:
                filtered_scores.append({
                    'title': entry.title,
                    'link': entry.link,
                    'description': entry.description
                })
    return filtered_scores

def get_pakistan_news():
    """
    Fetches and parses the latest cricket news for Pakistan.
    """
    news_feed = feedparser.parse(PAKISTAN_NEWS_URL)
    news_articles = []
    for entry in news_feed.entries:
        image_url = DEFAULT_NEWS_IMAGE_URL
        if 'media_content' in entry and entry.media_content:
            image_url = entry.media_content[0]['url']

        published_time = "Date not available"
        if 'published_parsed' in entry:
            published_time = time.strftime('%Y-%m-%d %H:%M', entry.published_parsed)

        news_articles.append({
            'title': entry.title,
            'link': entry.link,
            'description': entry.description,
            'image_url': image_url,
            'published': published_time
        })
    return news_articles

@app.route('/')
def index():
    live_scores = get_live_scores()
    pakistan_news = get_pakistan_news()
    last_updated = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    return render_template('index.html', 
                           scores=live_scores, 
                           news=pakistan_news,
                           last_updated=last_updated,
                           pakistan_flag_url=PAKISTAN_FLAG_URL)

if __name__ == '__main__':
    app.run(debug=True)
