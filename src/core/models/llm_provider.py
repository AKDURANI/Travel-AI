import os
from dotenv import load_dotenv
from typing import Literal, Optional, Any
from pydantic import BaseModel, Field
from src.config.settings import load_config
from langchain_groq import ChatGroq
from langchain_openai import ChatOpenAI


class ConfigLoader:
    """Helper class to load and access configuration."""
    
    def __init__(self):
        print(f"Loaded config.....")
        self.config = load_config()
    
    def __getitem__(self, key):
        return self.config[key]


class LLMProvider(BaseModel):
    """Provides access to Language Model instances.
    
    Formerly known as ModelLoader. Renamed for clarity.
    """
    model_provider: Literal["groq", "openai"] = "groq"
    config: Optional[ConfigLoader] = Field(default=None, exclude=True)

    def model_post_init(self, __context: Any) -> None:
        self.config = ConfigLoader()
    
    class Config:
        arbitrary_types_allowed = True
    
    def get_model(self):
        """Get the configured LLM model instance.
        
        Formerly named load_llm. Renamed to get_model for consistency.
        
        Returns:
            ChatGroq or ChatOpenAI instance
        """
        print("LLM loading...")
        print(f"Loading model from provider: {self.model_provider}")
        
        if self.model_provider == "groq":
            print("Loading LLM from Groq..............")
            groq_api_key = os.getenv("GROQ_API_KEY")
            model_name = self.config["llm"]["groq"]["model_name"]
            llm = ChatGroq(model=model_name, api_key=groq_api_key)
        elif self.model_provider == "openai":
            print("Loading LLM from OpenAI..............")
            openai_api_key = os.getenv("OPENAI_API_KEY")
            model_name = self.config["llm"]["openai"]["model_name"]
            llm = ChatOpenAI(model_name=model_name, api_key=openai_api_key)
        
        return llm
    
    # Legacy method name for backward compatibility during transition
    def load_llm(self):
        """Deprecated: Use get_model() instead."""
        return self.get_model()
