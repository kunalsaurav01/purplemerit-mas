from fastapi import FastAPI
import redis
from neo4j import GraphDatabase
import os

app = FastAPI(title="PurpleMerit MAS API")

# Read environment variables (from docker-compose.yml)
REDIS_HOST = os.getenv("REDIS_HOST", "redis")
REDIS_PORT = int(os.getenv("REDIS_PORT", 6379))
REDIS_PASSWORD = os.getenv("REDIS_PASSWORD", "StrongRedisPass123!")

NEO4J_URI = os.getenv("NEO4J_URI", "bolt://neo4j:7687")
NEO4J_USER = os.getenv("NEO4J_USER", "neo4j")
NEO4J_PASSWORD = os.getenv("NEO4J_PASSWORD", "StrongNeo4jPass123!")

# --- Redis connection ---
redis_client = redis.Redis(
    host=REDIS_HOST,
    port=REDIS_PORT,
    password=REDIS_PASSWORD,
    decode_responses=True
)

# --- Neo4j connection ---
neo4j_driver = GraphDatabase.driver(NEO4J_URI, auth=(NEO4J_USER, NEO4J_PASSWORD))

@app.get("/")
def root():
    return {"message": "🚀 PurpleMerit API is running!"}

@app.get("/health")
def health_check():
    # Redis Check
    try:
        redis_status = redis_client.ping()
    except Exception as e:
        redis_status = f"Redis error: {str(e)}"

    # Neo4j Check
    try:
        with neo4j_driver.session() as session:
            result = session.run("RETURN 'Neo4j is connected!' AS msg")
            neo4j_msg = result.single()["msg"]
    except Exception as e:
        neo4j_msg = f"Neo4j error: {str(e)}"

    return {
        "redis": "Connected ✅" if redis_status is True else redis_status,
        "neo4j": neo4j_msg
    }
