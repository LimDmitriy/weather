from pydantic import BaseModel

class WeatherLocation(BaseModel):
    latitude: float
    longitude: float


class CurrentWeather(BaseModel):
    time: str
    temperature: float
    temperature_unit: str
    feels_like: float
    humidity: int
    wind_speed: float
    wind_speed_unit: str
    weather_code: int

class WeatherResponse(BaseModel):
    location: WeatherLocation
    weather: CurrentWeather