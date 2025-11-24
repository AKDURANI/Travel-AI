"""AI Travel Agent using LangGraph workflow."""
from src.core.models.llm_provider import LLMProvider
from src.prompts.system_prompts import TRAVEL_AGENT_SYSTEM_PROMPT
from langgraph.graph import StateGraph, MessagesState, END, START
from langgraph.prebuilt import ToolNode, tools_condition
from src.tools.weather_tools import WeatherTools
from src.tools.place_tools import PlaceTools
from src.tools.calculator_tools import CalculatorTools
from src.tools.currency_tools import CurrencyTools


class TravelAgent:
    """AI agent for planning travel itineraries.
    
    Formerly GraphBuilder. Renamed to TravelAgent for better clarity about purpose.
    """
    
    def __init__(self, model_provider: str = "groq"):
        self.llm_provider = LLMProvider(model_provider=model_provider)
        self.llm = self.llm_provider.get_model()
        
        self.tools = []
        
        self.weather_tools = WeatherTools()
        self.place_tools = PlaceTools()
        self.calculator_tools = CalculatorTools()
        self.currency_tools = CurrencyTools()
        
        self.tools.extend([
            *self.weather_tools.weather_tool_list, 
            *self.place_tools.place_search_tool_list,
            *self.calculator_tools.calculator_tool_list,
            *self.currency_tools.currency_converter_tool_list
        ])
        
        self.llm_with_tools = self.llm.bind_tools(tools=self.tools)
        self.graph = None
        self.system_prompt = TRAVEL_AGENT_SYSTEM_PROMPT
    
    def process_query(self, state: MessagesState):
        """Process a user query and generate a response.
        
        Formerly agent_function. Renamed to process_query for clarity.
        """
        user_question = state["messages"]
        input_question = [self.system_prompt] + user_question
        response = self.llm_with_tools.invoke(input_question)
        return {"messages": [response]}
    
    def create_workflow(self):
        """Create and compile the LangGraph workflow.
        
        Formerly build_graph. Renamed to create_workflow for clarity.
        """
        graph_builder = StateGraph(MessagesState)
        graph_builder.add_node("agent", self.process_query)
        graph_builder.add_node("tools", ToolNode(tools=self.tools))
        graph_builder.add_edge(START, "agent")
        graph_builder.add_conditional_edges("agent", tools_condition)
        graph_builder.add_edge("tools", "agent")
        graph_builder.add_edge("agent", END)
        self.graph = graph_builder.compile()
        return self.graph
    
    def __call__(self):
        return self.create_workflow()
    
    # Legacy methods for backward compatibility
    def agent_function(self, state: MessagesState):
        """Deprecated: Use process_query() instead."""
        return self.process_query(state)
    
    def build_graph(self):
        """Deprecated: Use create_workflow() instead."""
        return self.create_workflow()


# Legacy alias
GraphBuilder = TravelAgent
