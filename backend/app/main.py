from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.agents.orchestrator import VeracityOrchestrator
from app.core.neo4j_client import get_all_nodes
from pydantic import BaseModel

app = FastAPI(title="Veracity ADK System")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

orchestrator = VeracityOrchestrator()

class Query(BaseModel):
    keyword: str

@app.post("/api/scan")
async def scan_endpoint(q: Query):
    result = await orchestrator.start_investigation(q.keyword)
    return {"status": "success", "report": result}

@app.get("/api/graph")
async def get_graph():
    return get_all_nodes()