"""Tavily Search API service for location searches."""
from langchain_tavily import TavilySearch


class TavilySearchService:
    """Service for searching places using Tavily Search API.
    
    Formerly TavilyPlaceSearchTool. Renamed for clarity.
    """
    
    def __init__(self):
        pass

    def search_attractions(self, place: str) -> dict:
        """Search for attractions in the specified place using TavilySearch."""
        tavily_tool = TavilySearch(topic="general", include_answer="advanced")
        result = tavily_tool.invoke({"query": f"top attractive places in and around {place}"})
        if isinstance(result, dict) and result.get("answer"):
            return result["answer"]
        return result
    
    def search_restaurants(self, place: str) -> dict:
        """Search for available restaurants in the specified place using TavilySearch."""
        tavily_tool = TavilySearch(topic="general", include_answer="advanced")
        result = tavily_tool.invoke({"query": f"what are the top 10 restaurants and eateries in and around {place}."})
        if isinstance(result, dict) and result.get("answer"):
            return result["answer"]
        return result
    
    def search_activities(self, place: str) -> dict:
        """Search for popular activities in the specified place using TavilySearch."""
        tavily_tool = TavilySearch(topic="general", include_answer="advanced")
        result = tavily_tool.invoke({"query": f"activities in and around {place}"})
        if isinstance(result, dict) and result.get("answer"):
            return result["answer"]
        return result

    def search_transportation(self, place: str) -> dict:
        """Search for available modes of transportation in the specified place using TavilySearch."""
        tavily_tool = TavilySearch(topic="general", include_answer="advanced")
        result = tavily_tool.invoke({"query": f"What are the different modes of transportations available in {place}"})
        if isinstance(result, dict) and result.get("answer"):
            return result["answer"]
        return result
    
    # Legacy method names for backward compatibility
    tavily_search_attractions = search_attractions
    tavily_search_restaurants = search_restaurants
    tavily_search_activity = search_activities
    tavily_search_transportation = search_transportation


# Legacy alias
TavilyPlaceSearchTool = TavilySearchService
