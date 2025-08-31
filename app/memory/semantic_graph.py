from neo4j import GraphDatabase
from app.config import settings


class SemanticGraph:
def __init__(self):
self.driver = GraphDatabase.driver(settings.neo4j_uri, auth=(settings.neo4j_user, settings.neo4j_password))


def upsert_customer_interest(self, customer_id: str, topic: str):
with self.driver.session() as s:
s.run("""
MERGE (c:Customer {id:$cid})
MERGE (t:Topic {name:$topic})
MERGE (c)-[:INTERESTED_IN]->(t)
""", {"cid": customer_id, "topic": topic})


def recommend_topics(self, customer_id: str, k:int=3):
q = """
MATCH (c:Customer {id:$cid})-[:INTERESTED_IN]->(:Topic)<-[:INTERESTED_IN]-(other:Customer)
MATCH (other)-[:INTERESTED_IN]->(t:Topic)
WHERE NOT (c)-[:INTERESTED_IN]->(t)
RETURN t.name AS topic, count(*) AS score ORDER BY score DESC LIMIT $k
"""
with self.driver.session() as s:
return [r["topic"] for r in s.run(q, {"cid": customer_id, "k": k})]