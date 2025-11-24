"""Currency conversion tools for LangChain agents."""
import os
from src.services.currency.exchange_rate import CurrencyConverter
from typing import List
from langchain.tools import tool
from dotenv import load_dotenv


class CurrencyTools:
    """Tools for currency conversion.
    
    Formerly CurrencyConverterTool. Renamed for consistency.
    """
    
    def __init__(self):
        load_dotenv()
        self.api_key = os.environ.get("EXCHANGE_RATE_API_KEY")
        self.currency_service = CurrencyConverter(self.api_key)
        self.currency_converter_tool_list = self.get_tools()

    def get_tools(self) -> List:
        """Get all currency-related tools.
        
        Formerly _setup_tools. Renamed to get_tools for clarity.
        """
        @tool
        def convert_currency(amount: float, from_currency: str, to_currency: str):
            """Convert amount from one currency to another"""
            return self.currency_service.convert(amount, from_currency, to_currency)
        
        return [convert_currency]
    
    # Legacy method name
    def _setup_tools(self) -> List:
        """Deprecated: Use get_tools() instead."""
        return self.get_tools()


# Legacy alias
CurrencyConverterTool = CurrencyTools
