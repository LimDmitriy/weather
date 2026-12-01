import httpx
from fastapi import FastAPI, HTTPException
from app.schemas.weather import WeatherResponse
from app.clients.open_meteo import OpenMeteoClient

app = FastAPI()

app = FastAPI(title="WeatherHub")
open_meteo_client = OpenMeteoClient()


@app.get("/")
async def root():
    return ({"message": "WaetherHub API is running!"})

@app.get("/health/")
async def health_check():
    return {"status": "ok"}


@app.get("/weather/", response_model=WeatherResponse)
async def get_weather(latitude: float, longitude: float):

    try:
        data = await open_meteo_client.get_weather(latitude, longitude)

    except httpx.HTTPStatusError:
        raise HTTPException(
            status_code=502,
            detail="Weather provider is unavailable",
        )

    current = data["current"]
    units = data["current_units"]
    return {
        "location": {
            "latitude": data["latitude"],
            "longitude": data["longitude"]
        },
        "weather": {
            "time": current["time"],
            "temperature": current["temperature_2m"],
            "temperature_unit": units["temperature_2m"],
            "feels_like": current["apparent_temperature"],
            "humidity": current["relative_humidity_2m"],
            "wind_speed": current["wind_speed_10m"],
            "wind_speed_unit": units["wind_speed_10m"],
            "weather_code": current["weather_code"],
        },

    }