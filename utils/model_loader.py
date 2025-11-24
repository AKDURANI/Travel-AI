"""Backward compatibility imports for legacy code."""

from src.core.models.llm_provider import LLMProvider as ModelLoader
from src.config.settings import load_config

__all__ = ['ModelLoader', 'load_config']