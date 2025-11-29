import asyncio
from app.agents.search_agent import SearchAgent
from app.agents.social_agents.twitter import TwitterAgent
from app.agents.social_agents.reddit import RedditAgent
from app.agents.cib_agent import CIBAgent
from app.agents.analyst_agent import AnalystAgent

class VeracityOrchestrator:
    def __init__(self):
        self.search = SearchAgent()
        self.twitter = TwitterAgent()
        self.reddit = RedditAgent()
        self.cib = CIBAgent()
        self.analyst = AnalystAgent()

    async def start_investigation(self, keyword: str):
        # 1. Gather
        print("🚀 Starting Swarm...")
        truth, tw_data, rd_data = await asyncio.gather(
            self.search.run(f"Facts about {keyword}"),
            self.twitter.run(f"Search {keyword}"),
            self.reddit.run(f"Search {keyword}")
        )
        
        # 2. Map Network
        await self.cib.run(f"Map actors found in: {tw_data} {rd_data} for topic {keyword}")
        
        # 3. Analyze
        report = await self.analyst.run(
            f"Ground Truth: {truth}. Social: {tw_data}, {rd_data}. Create JSON Report."
        )
        return report