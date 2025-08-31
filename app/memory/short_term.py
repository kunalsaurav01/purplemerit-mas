from typing import List, Dict, Any
import json
import redis
from app.config import settings


r = redis.Redis.from_url(settings.redis_url, decode_responses=True)


WINDOW_LIMIT = 50 # messages


class ShortTermMemory:
@staticmethod
def key(convo_id: str) -> str:
return f"stm:{convo_id}"


def append(self, convo_id: str, msg: Dict[str, Any]):
r.lpush(self.key(convo_id), json.dumps(msg))
r.ltrim(self.key(convo_id), 0, WINDOW_LIMIT-1)


def window(self, convo_id: str) -> List[Dict[str, Any]]:
return [json.loads(x) for x in r.lrange(self.key(convo_id), 0, WINDOW_LIMIT-1)]


def clear(self, convo_id: str):
r.delete(self.key(convo_id))