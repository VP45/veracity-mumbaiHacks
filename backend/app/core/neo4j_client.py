from neo4j import GraphDatabase
from app.config import NEO4J_URI, NEO4J_USER, NEO4J_PASS

driver = GraphDatabase.driver(NEO4J_URI, auth=(NEO4J_USER, NEO4J_PASS))

def add_node_interaction(source, target, label, sentiment):
    query = """
    MERGE (n:Entity {id: $source})
    MERGE (m:Entity {id: $target})
    MERGE (n)-[:INTERACTS {type: $label, sentiment: $sentiment}]->(m)
    """
    with driver.session() as session:
        session.run(query, source=source, target=target, label=label, sentiment=sentiment)

def get_all_nodes():
    query = """
    MATCH (n)-[r]->(m)
    RETURN n.id as source, m.id as target, type(r) as type
    LIMIT 100
    """
    nodes = set()
    links = []
    with driver.session() as session:
        result = session.run(query)
        for record in result:
            nodes.add(record["source"])
            nodes.add(record["target"])
            links.append({"source": record["source"], "target": record["target"], "type": record["type"]})
    
    return {"nodes": [{"id": n} for n in nodes], "links": links}