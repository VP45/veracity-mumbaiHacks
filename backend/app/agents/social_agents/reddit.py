from app.agents.base_agent import BaseADKAgent
def scrape_reddit(keyword: str): return f"Found 20 threads about {keyword}."

class RedditAgent(BaseADKAgent):
    def __init__(self):
        super().__init__(
            name="RedditAgent",
            tools=[scrape_reddit],
            instruction="Scrape Reddit for the keyword."
        )