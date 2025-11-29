from app.agents.base_agent import BaseADKAgent
from app.tools.graph_tools import map_threat_actor

class CIBAgent(BaseADKAgent):
    def __init__(self):
        super().__init__(
            name="CIB_Graph_Agent",
            tools=[map_threat_actor],
            instruction="You identify bot networks. Extract usernames from text and use map_threat_actor to log them to Neo4j."
        )