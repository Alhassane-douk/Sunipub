from pydantic import BaseModel
from typing import Optional

class AirQuality(BaseModel):
    city: str
    aqi: int
    pollutant: str
    concentration: float

class WaterLevel(BaseModel):
    location: str
    level: float
    unit: str

class ClimateData(BaseModel):
    station_id: str
    temperature: float
    humidity: float
    pressure: float