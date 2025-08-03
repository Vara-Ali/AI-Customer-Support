from fastapi import FastAPI, Request
from pydantic import BaseModel
from llm_agent import get_query_engine
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Enable CORS for frontend integration later
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load query engine once
query_engine = get_query_engine()

# Define request schema
class QueryRequest(BaseModel):
    query: str

@app.post("/query")
async def handle_query(request: QueryRequest):
    response = query_engine.query(request.query)
    return {"response": str(response)}
