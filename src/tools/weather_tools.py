"""Weather tools for LangChain agents."""
import os
from src.services.weather.openweather import WeatherForecastTool
from langchain.tools import tool
from typing import List
from dotenv import load_dotenv


class WeatherTools:
    """Tools for getting weather information.
    
    Formerly WeatherInfoTool. Renamed for consistency.
    """
    
    def __init__(self):
        load_dotenv()
        self.api_key = os.environ.get("OPENWEATHERMAP_API_KEY")
        self.weather_service = WeatherForecastTool(self.api_key)
        self.weather_tool_list = self.get_tools()
    
    def get_tools(self) -> List:
        """Get all weather-related tools.
        
        Formerly _setup_tools. Renamed to get_tools for clarity.
        """
        @tool
        def get_current_weather(city: str) -> str:
            """Get current weather for a city"""
            weather_data = self.weather_service.get_current_weather(city)
            if weather_data:
                temp = weather_data.get('main', {}).get('temp', 'N/A')
                desc = weather_data.get('weather', [{}])[0].get('description', 'N/A')
                return f"Current weather in {city}: {temp}°C, {desc}"
            return f"Could not fetch weather for {city}"
        
        @tool
        def get_weather_forecast(city: str) -> str:
            """Get weather forecast for a city"""
            forecast_data = self.weather_service.get_forecast_weather(city)
            if forecast_data and 'list' in forecast_data:
                forecast_summary = []
                for i in range(len(forecast_data['list'])):
                    item = forecast_data['list'][i]
                    date = item['dt_txt'].split(' ')[0]
                    temp = item['main']['temp']
                    desc = item['weather'][0]['description']
                    forecast_summary.append(f"{date}: {temp} degree celcius , {desc}")
                return f"Weather forecast for {city}:\n" + "\n".join(forecast_summary)
            return f"Could not fetch forecast for {city}"
    
        return [get_current_weather, get_weather_forecast]
    
    # Legacy method name
    def _setup_tools(self) -> List:
        """Deprecated: Use get_tools() instead."""
        return self.get_tools()


# Legacy alias
WeatherInfoTool = WeatherTools
