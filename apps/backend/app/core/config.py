from dotenv import load_dotenv
import os

load_dotenv()

class Settings:
    OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY")
    NEWS_API_KEY = os.getenv("NEWS_API_KEY")

settings = Settings()
