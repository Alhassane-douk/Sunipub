from fastapi import FastAPI
from typing import List
from src.models import AirQuality, WaterLevel, ClimateData

app = FastAPI()

# Sample data
sample_air_quality = [
    AirQuality(city="New York", aqi=45, pollutant="PM2.5", concentration=11.2),
    AirQuality(city="Los Angeles", aqi=55, pollutant="O3", concentration=45.6),
]

sample_water_levels = [
    WaterLevel(location="Lake Michigan", level=176.5, unit="meters"),
    WaterLevel(location="Mississippi River", level=5.2, unit="meters"),
]

sample_climate_data = [
    ClimateData(station_id="USW00094728", temperature=15.5, humidity=60.2, pressure=1012.5),
    ClimateData(station_id="USC00045115", temperature=22.1, humidity=75.0, pressure=1009.1),
]


@app.get("/")
def read_root():
    return {"message": "Welcome to the Environmental Data API"}

@app.get("/api/air-quality", response_model=List[AirQuality])
def get_air_quality():
    return sample_air_quality

@app.get("/api/water-levels", response_model=List[WaterLevel])
def get_water_levels():
    return sample_water_levels

@app.get("/api/climate-data", response_model=List[ClimateData])
def get_climate_data():
    return sample_climate_data