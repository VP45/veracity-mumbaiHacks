from app.core.neo4j_client import add_node_interaction

def map_threat_actor(user: str, topic: str, risk: str):
    add_node_interaction(user, topic, "SPREADS_MISINFO", risk)
    return "Graph Updated"