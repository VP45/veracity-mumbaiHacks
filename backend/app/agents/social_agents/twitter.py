from app.agents.base_agent import BaseADKAgent
# Mock tool for demo purposes
def scrape_twitter(keyword: str): return f"Found 50 tweets about {keyword}. Sentiment: Negative."

class TwitterAgent(BaseADKAgent):
    def __init__(self):
        super().__init__(
            name="TwitterAgent",
            tools=[scrape_twitter],
            instruction="Scrape Twitter for the keyword."
        )