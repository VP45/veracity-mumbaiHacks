from app.agents.base_agent import BaseADKAgent

class AnalystAgent(BaseADKAgent):
    def __init__(self):
        super().__init__(
            name="AnalystAgent",
            instruction="Analyze the conflict between Ground Truth and Social Chatter. Output valid JSON with veracity_score."
        )