from typing import Optional, Dict, Any
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from sqlalchemy import text
from app.config import settings


engine = create_async_engine(settings.sqlalchemy_database_url, future=True)
SessionLocal = async_sessionmaker(engine, expire_on_commit=False)


async def init_db():
async with engine.begin() as conn:
await conn.execute(text("""
CREATE TABLE IF NOT EXISTS customers (
id TEXT PRIMARY KEY,
email TEXT, name TEXT,
prefs_json TEXT,
history_json TEXT
);
"""))


async def upsert_customer(cid: str, email: str|None, name: str|None, prefs: Dict[str,Any], history: Dict[str,Any]):
async with SessionLocal() as s:
await s.execute(text("""
INSERT INTO customers(id,email,name,prefs_json,history_json)
VALUES (:id,:email,:name,:prefs,:history)
ON CONFLICT(id) DO UPDATE SET
email=excluded.email,
name=excluded.name,
prefs_json=excluded.prefs_json,
history_json=excluded.history_json
"""), {"id":cid, "email":email, "name":name,
"prefs":str(prefs), "history":str(history)})
await s.commit()


async def get_customer(cid: str) -> Optional[dict]:
async with SessionLocal() as s:
res = await s.execute(text("SELECT * FROM customers WHERE id=:id"), {"id": cid})
row = res.mappings().first()
return dict(row) if row else None