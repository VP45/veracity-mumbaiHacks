from app.agents.base_agent import BaseADKAgent
from app.tools.search_tools import google_search

class SearchAgent(BaseADKAgent):
    def __init__(self):
        super().__init__(
            name="GoogleSearchAgent",
            tools=[google_search],
            instruction="You are a Fact Checker. Use google_search to verify claims."
        )