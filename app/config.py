from pydantic_settings import BaseSettings


class Settings(BaseSettings):
env: str = "dev"
api_port: int = 8000
redis_url: str = "redis://localhost:6379/0"
sqlalchemy_database_url: str = "sqlite+aiosqlite:///./var/app.db"
neo4j_uri: str = "bolt://localhost:7687"
neo4j_user: str = "neo4j"
neo4j_password: str = "neo4j"
mcp_server_url: str = "http://localhost:8010"
jwt_secret: str = "change_me"
jwt_alg: str = "HS256"


settings = Settings()