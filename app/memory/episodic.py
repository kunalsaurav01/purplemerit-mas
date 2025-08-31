from typing import List, Dict, Any
import redis
from app.config import settings


r = redis.Redis.from_url(settings.redis_url, decode_responses=True)


class EpisodicMemory:
@staticmethod
def key() -> str:
return "episodic"


def add_episode(self, pattern: str, outcome: str, score: float):
r.zadd(self.key(), {f"{pattern}||{outcome}": score})


def best_patterns(self, top_k:int=5) -> List[Dict[str,Any]]:
items = r.zrevrange(self.key(), 0, top_k-1, withscores=True)
out = []
for s, score in items:
pattern, outcome = s.split("||", 1)
out.append({"pattern": pattern, "outcome": outcome, "score": score})
return out