from fastapi import APIRouter, HTTPException
import requests
from app.core.config import settings

router = APIRouter()

@router.get("/weather")
async def get_weather(city: str):
    """
    Fetch weather data for a given city using OpenWeather API.
    """
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={settings.OPENWEATHER_API_KEY}&units=metric"
    
    response = requests.get(url)
    if response.status_code != 200:
        raise HTTPException(status_code=response.status_code, detail="Error fetching weather data")

    data = response.json()

    # Format the response for frontend
    formatted_data = {
        "city": data.get("name"),
        "country": data["sys"].get("country"),
        "temperature": data["main"].get("temp"),
        "feels_like": data["main"].get("feels_like"),
        "humidity": data["main"].get("humidity"),
        "description": data["weather"][0].get("description"),
        "icon": data["weather"][0].get("icon")
    }

    return formatted_data
