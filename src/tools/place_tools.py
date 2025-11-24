"""Place search tools for LangChain agents."""
import os
from src.services.places.google_places import GooglePlacesService
from src.services.places.tavily_search import TavilySearchService
from typing import List
from langchain.tools import tool
from dotenv import load_dotenv


class PlaceTools:
    """Tools for searching places, restaurants, activities, and transportation.
    
    Formerly PlaceSearchTool. Renamed for consistency.
    """
    
    def __init__(self):
        load_dotenv()
        self.google_api_key = os.environ.get("GPLACES_API_KEY")
        self.google_places = GooglePlacesService(self.google_api_key)
        self.tavily = TavilySearchService()
        self.place_search_tool_list = self.get_tools()

    def get_tools(self) -> List:
        """Get all place-related tools.
        
        Formerly _setup_tools. Renamed to get_tools for clarity.
        """
        @tool
        def search_attractions(place: str) -> str:
            """Search attractions of a place"""
            try:
                attraction_result = self.google_places.search_attractions(place)
                if attraction_result:
                    return f"Following are the attractions of {place} as suggested by google: {attraction_result}"
            except Exception as e:
                tavily_result = self.tavily.search_attractions(place)
                return f"Google cannot find the details due to {e}. \nFollowing are the attractions of {place}: {tavily_result}"
        
        @tool
        def search_restaurants(place: str) -> str:
            """Search restaurants of a place"""
            try:
                restaurants_result = self.google_places.search_restaurants(place)
                if restaurants_result:
                    return f"Following are the restaurants of {place} as suggested by google: {restaurants_result}"
            except Exception as e:
                tavily_result = self.tavily.search_restaurants(place)
                return f"Google cannot find the details due to {e}. \nFollowing are the restaurants of {place}: {tavily_result}"
        
        @tool
        def search_activities(place: str) -> str:
            """Search activities of a place"""
            try:
                activities_result = self.google_places.search_activities(place)
                if activities_result:
                    return f"Following are the activities in and around {place} as suggested by google: {activities_result}"
            except Exception as e:
                tavily_result = self.tavily.search_activities(place)
                return f"Google cannot find the details due to {e}. \nFollowing are the activities of {place}: {tavily_result}"
        
        @tool
        def search_transportation(place: str) -> str:
            """Search transportation of a place"""
            try:
                transport_result = self.google_places.search_transportation(place)
                if transport_result:
                    return f"Following are the modes of transportation available in {place} as suggested by google: {transport_result}"
            except Exception as e:
                tavily_result = self.tavily.search_transportation(place)
                return f"Google cannot find the details due to {e}. \nFollowing are the modes of transportation available in {place}: {tavily_result}"
        
        return [search_attractions, search_restaurants, search_activities, search_transportation]
    
    # Legacy method name
    def _setup_tools(self) -> List:
        """Deprecated: Use get_tools() instead."""
        return self.get_tools()


# Legacy alias
PlaceSearchTool = PlaceTools
