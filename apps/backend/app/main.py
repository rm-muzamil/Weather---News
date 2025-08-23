from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import weather, news  # add ai
import os 


# from dotenv import load_dotenv
# load_dotenv()

app = FastAPI(title="Weather & News API")


# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Or specify ["http://localhost:3000"]
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# # Register routes
app.include_router(weather.router, prefix="/api", tags=["Weather"])
app.include_router(news.router, prefix="/api", tags=["News"])
# app.include_router(ai_summary.router, prefix="/api", tags=["AI"])  # add AI route
# app.include_router(ai_summary.router, prefix="/api", tags=["AI Summary"])

@app.get("/")
async def root():
    return {"message": "Weather & News API is running"}
