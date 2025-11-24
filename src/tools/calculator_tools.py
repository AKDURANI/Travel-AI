"""Calculator tools for LangChain agents."""
from src.services.calculator.expense_calculator import Calculator
from typing import List
from langchain.tools import tool


class CalculatorTools:
    """Tools for expense calculations.
    
    Formerly CalculatorTool. Renamed for consistency.
    """
    
    def __init__(self):
        self.calculator = Calculator()
        self.calculator_tool_list = self.get_tools()

    def get_tools(self) -> List:
        """Get all calculator-related tools.
        
        Formerly _setup_tools. Renamed to get_tools for clarity.
        """
        @tool
        def estimate_total_hotel_cost(price_per_night: str, total_days: float) -> float:
            """Calculate total hotel cost"""
            return self.calculator.multiply(price_per_night, total_days)
        
        @tool
        def calculate_total_expense(costs: List[float]) -> float:
            """Calculate total expense of the trip"""
            return self.calculator.calculate_total(*costs)
        
        @tool
        def calculate_daily_expense_budget(total_cost: float, days: int) -> float:
            """Calculate daily expense"""
            return self.calculator.calculate_daily_budget(total_cost, days)
        
        return [estimate_total_hotel_cost, calculate_total_expense, calculate_daily_expense_budget]
    
    # Legacy method name
    def _setup_tools(self) -> List:
        """Deprecated: Use get_tools() instead."""
        return self.get_tools()


# Legacy alias
CalculatorTool = CalculatorTools
