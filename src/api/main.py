"""FastAPI backend for AI Travel Planner."""
from dotenv import load_dotenv
import os

# Load env vars first
load_dotenv()
print(f"DEBUG: GROQ_API_KEY loaded: {'GROQ_API_KEY' in os.environ}")

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from src.core.agent.travel_agent import TravelAgent
from starlette.responses import JSONResponse
import datetime
from pydantic import BaseModel

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # set specific origins in prod
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class QueryRequest(BaseModel):
    question: str


@app.post("/query")
async def query_travel_agent(query: QueryRequest):
    try:
        print(query)
        agent = TravelAgent(model_provider="groq")
        workflow = agent()

        # Save workflow graph visualization
        png_graph = workflow.get_graph().draw_mermaid_png()
        with open("my_graph.png", "wb") as f:
            f.write(png_graph)

        print(f"Graph saved as 'my_graph.png' in {os.getcwd()}")
        
        # Process query
        messages = {"messages": [query.question]}
        output = workflow.invoke(messages)

        # Extract final response
        if isinstance(output, dict) and "messages" in output:
            final_output = output["messages"][-1].content
        else:
            final_output = str(output)
        
        return {"answer": final_output}
    except Exception as e:
        return JSONResponse(status_code=500, content={"error": str(e)})
