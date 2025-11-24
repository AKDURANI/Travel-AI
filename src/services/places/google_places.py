"""Google Places API service for location searches."""
import os
import json
from langchain_google_community import GooglePlacesTool, GooglePlacesAPIWrapper


class GooglePlacesService:
    """Service for searching places using Google Places API.
    
    Formerly GooglePlaceSearchTool. Renamed for clarity.
    """
    
    def __init__(self, api_key: str):
        self.places_wrapper = GooglePlacesAPIWrapper(gplaces_api_key=api_key)
        self.places_tool = GooglePlacesTool(api_wrapper=self.places_wrapper)
    
    def search_attractions(self, place: str) -> dict:
        """Search for attractions in the specified place using GooglePlaces API."""
        return self.places_tool.run(f"top attractive places in and around {place}")
    
    def search_restaurants(self, place: str) -> dict:
        """Search for available restaurants in the specified place using GooglePlaces API."""
        return self.places_tool.run(f"what are the top 10 restaurants and eateries in and around {place}?")
    
    def search_activities(self, place: str) -> dict:
        """Search for popular activities in the specified place using GooglePlaces API."""
        return self.places_tool.run(f"Activities in and around {place}")

    def search_transportation(self, place: str) -> dict:
        """Search for available modes of transportation in the specified place using GooglePlaces API."""
        return self.places_tool.run(f"What are the different modes of transportations available in {place}")
    
    # Legacy method names for backward compatibility
    google_search_attractions = search_attractions
    google_search_restaurants = search_restaurants
    google_search_activity = search_activities
    google_search_transportation = search_transportation


# Legacy alias
GooglePlaceSearchTool = GooglePlacesService
