from fastapi import APIRouter, HTTPException
import requests
from app.core.config import settings

router = APIRouter()

@router.get("/news")
async def get_news(country: str = "us", category: str = "general"):
    """
    Fetch top headlines for a given country using NewsAPI.
    """
    url = f"https://newsapi.org/v2/top-headlines?country={country}&category={category}&apiKey={settings.NEWS_API_KEY}"

    response = requests.get(url)
    if response.status_code != 200:
        raise HTTPException(status_code=response.status_code, detail="Error fetching news data")

    data = response.json()

    # Format the response for frontend
    articles = []
    for article in data.get("articles", []):
        articles.append({
            "title": article.get("title"),
            "description": article.get("description"),
            "url": article.get("url"),
            "image": article.get("urlToImage"),
            "source": article["source"].get("name"),
            "published_at": article.get("publishedAt")
        })

    return {"articles": articles[:10]}  # return top 10 articles
