from flask import Flask, render_template, request
import requests
from datetime import datetime, timedelta

app = Flask(__name__)
API_KEY = "00dec4b8d0924b7a8e18db4cb043fef1"  # 🗝️ Your NewsAPI key

@app.route('/', methods=['GET', 'POST'])
def home():
    query = None
    category = request.args.get('category', 'general')

    # Search functionality
    if request.method == 'POST':
        query = request.form['search']
        url = f"https://newsapi.org/v2/everything?q={query}&language=en&sortBy=publishedAt&apiKey={API_KEY}"
    else:
        url = f"https://newsapi.org/v2/top-headlines?country=in&category={category}&apiKey={API_KEY}"

    response = requests.get(url)
    articles = response.json().get('articles', [])

    # World news
    world_url = f"https://newsapi.org/v2/top-headlines?language=en&apiKey={API_KEY}"
    world_articles = requests.get(world_url).json().get('articles', [])

    # Archive news (past 7 days)
    from_date = (datetime.now() - timedelta(days=7)).strftime('%Y-%m-%d')
    to_date = datetime.now().strftime('%Y-%m-%d')
    archive_url = f"https://newsapi.org/v2/everything?q=India&from={from_date}&to={to_date}&sortBy=publishedAt&language=en&apiKey={API_KEY}"
    archive_articles = requests.get(archive_url).json().get('articles', [])

    # Trending news
    trending_url = f"https://newsapi.org/v2/top-headlines?country=in&apiKey={API_KEY}"
    trending_articles = requests.get(trending_url).json().get('articles', [])

    # Live news videos (YouTube live streams)
    news_videos = [
        {"title": "NDTV Live", "url": "https://www.youtube.com/embed/live_stream?channel=UC9RM-iSvTu1uPJb8X5yp3EQ"},
        {"title": "BBC News Live", "url": "https://www.youtube.com/embed/live_stream?channel=UC16niRr50-MSBwiO3YDb3RA"},
        {"title": "CNN Live", "url": "https://www.youtube.com/embed/live_stream?channel=UCupvZG-5ko_eiXAupbDfxWw"},
        {"title": "Al Jazeera English", "url": "https://www.youtube.com/embed/live_stream?channel=UCNye-wNBqNL5ZzHSJj3l8Bg"},
    ]

    return render_template(
        'index.html',
        articles=articles,
        world_articles=world_articles,
        archive_articles=archive_articles,
        trending_articles=trending_articles,
        news_videos=news_videos,
        query=query,
        category=category
    )

if __name__ == '__main__':
    app.run(debug=True)
