"""Backward compatibility imports for legacy code."""

# Import new classes but expose with old names
from src.core.agent.travel_agent import TravelAgent as GraphBuilder
from src.core.models.llm_provider import LLMProvider as ModelLoader

__all__ = ['GraphBuilder', 'ModelLoader']