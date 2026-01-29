"""
Weather Lookup Tool
Retrieves weather information for specified locations
"""

import json
from typing import Dict, Any, Optional
from datetime import datetime, timedelta
import random


def get_weather(location: str, units: str = "metric") -> Dict[str, Any]:
    """
    Retrieves weather data for a specified location.
    
    Args:
        location: City name or coordinates
        units: Temperature units ('metric' or 'imperial')
    
    Returns:
        Dictionary containing weather information
    """
    try:
        # In production, this would call a real weather API
        # (e.g., OpenWeatherMap, WeatherAPI, etc.)
        
        # Mock weather data for demonstration
        temp_unit = "°C" if units == "metric" else "°F"
        base_temp = random.randint(15, 30) if units == "metric" else random.randint(60, 85)
        
        weather_conditions = [
            "Clear", "Partly Cloudy", "Cloudy", "Light Rain", 
            "Rain", "Thunderstorm", "Snow", "Fog"
        ]
        
        current_weather = {
            "location": location,
            "coordinates": {
                "latitude": round(random.uniform(-90, 90), 4),
                "longitude": round(random.uniform(-180, 180), 4)
            },
            "current": {
                "temperature": base_temp,
                "feels_like": base_temp - random.randint(0, 3),
                "condition": random.choice(weather_conditions),
                "humidity": random.randint(40, 90),
                "wind_speed": round(random.uniform(0, 25), 1),
                "wind_direction": random.choice(["N", "NE", "E", "SE", "S", "SW", "W", "NW"]),
                "pressure": random.randint(990, 1030),
                "visibility": random.randint(5, 10),
                "uv_index": random.randint(0, 11)
            },
            "units": {
                "temperature": temp_unit,
                "wind_speed": "km/h" if units == "metric" else "mph",
                "pressure": "hPa",
                "visibility": "km" if units == "metric" else "miles"
            },
            "timestamp": datetime.utcnow().isoformat(),
            "status": "success"
        }
        
        return current_weather
        
    except Exception as e:
        return {
            "location": location,
            "status": "error",
            "error": str(e),
            "timestamp": datetime.utcnow().isoformat()
        }


def get_weather_forecast(
    location: str,
    days: int = 5,
    units: str = "metric"
) -> Dict[str, Any]:
    """
    Get weather forecast for multiple days.
    
    Args:
        location: City name or coordinates
        days: Number of days to forecast (1-7)
        units: Temperature units
    
    Returns:
        Dictionary with forecast data
    """
    try:
        days = min(max(days, 1), 7)  # Limit to 1-7 days
        temp_unit = "°C" if units == "metric" else "°F"
        
        forecast = {
            "location": location,
            "forecast_days": days,
            "forecast": []
        }
        
        for i in range(days):
            date = datetime.utcnow() + timedelta(days=i)
            base_temp = random.randint(15, 30) if units == "metric" else random.randint(60, 85)
            
            day_forecast = {
                "date": date.strftime("%Y-%m-%d"),
                "day_of_week": date.strftime("%A"),
                "temperature": {
                    "high": base_temp + random.randint(0, 5),
                    "low": base_temp - random.randint(5, 10),
                    "unit": temp_unit
                },
                "condition": random.choice([
                    "Sunny", "Partly Cloudy", "Cloudy", "Rain", "Thunderstorm"
                ]),
                "precipitation_chance": random.randint(0, 100),
                "humidity": random.randint(40, 90),
                "wind_speed": round(random.uniform(5, 20), 1)
            }
            forecast["forecast"].append(day_forecast)
        
        forecast["status"] = "success"
        forecast["timestamp"] = datetime.utcnow().isoformat()
        
        return forecast
        
    except Exception as e:
        return {
            "location": location,
            "status": "error",
            "error": str(e)
        }


def get_weather_alerts(location: str) -> Dict[str, Any]:
    """
    Get weather alerts and warnings for a location.
    
    Args:
        location: City name or coordinates
    
    Returns:
        Dictionary with alert information
    """
    try:
        # Mock alerts for demonstration
        alert_types = [
            "Heat Advisory", "Severe Thunderstorm Warning",
            "Flood Watch", "Winter Storm Warning", "High Wind Warning"
        ]
        
        # Randomly decide if there are alerts (30% chance)
        has_alerts = random.random() < 0.3
        
        result = {
            "location": location,
            "alerts": [],
            "alert_count": 0,
            "timestamp": datetime.utcnow().isoformat(),
            "status": "success"
        }
        
        if has_alerts:
            num_alerts = random.randint(1, 2)
            for i in range(num_alerts):
                alert = {
                    "type": random.choice(alert_types),
                    "severity": random.choice(["Minor", "Moderate", "Severe", "Extreme"]),
                    "start_time": datetime.utcnow().isoformat(),
                    "end_time": (datetime.utcnow() + timedelta(hours=random.randint(6, 48))).isoformat(),
                    "description": "This is a sample weather alert description."
                }
                result["alerts"].append(alert)
            
            result["alert_count"] = len(result["alerts"])
        
        return result
        
    except Exception as e:
        return {
            "location": location,
            "status": "error",
            "error": str(e)
        }


def get_air_quality(location: str) -> Dict[str, Any]:
    """
    Get air quality information for a location.
    
    Args:
        location: City name or coordinates
    
    Returns:
        Dictionary with air quality data
    """
    try:
        aqi_value = random.randint(0, 200)
        
        # Determine AQI category
        if aqi_value <= 50:
            category = "Good"
            color = "Green"
        elif aqi_value <= 100:
            category = "Moderate"
            color = "Yellow"
        elif aqi_value <= 150:
            category = "Unhealthy for Sensitive Groups"
            color = "Orange"
        elif aqi_value <= 200:
            category = "Unhealthy"
            color = "Red"
        else:
            category = "Very Unhealthy"
            color = "Purple"
        
        return {
            "location": location,
            "aqi": {
                "value": aqi_value,
                "category": category,
                "color": color
            },
            "pollutants": {
                "pm25": round(random.uniform(0, 100), 2),
                "pm10": round(random.uniform(0, 150), 2),
                "o3": round(random.uniform(0, 100), 2),
                "no2": round(random.uniform(0, 100), 2),
                "co": round(random.uniform(0, 10), 2)
            },
            "timestamp": datetime.utcnow().isoformat(),
            "status": "success"
        }
        
    except Exception as e:
        return {
            "location": location,
            "status": "error",
            "error": str(e)
        }


if __name__ == "__main__":
    # Test the functions
    print("Current Weather:")
    print(json.dumps(get_weather("New York", "imperial"), indent=2))
    
    print("\n5-Day Forecast:")
    print(json.dumps(get_weather_forecast("London", 5), indent=2))