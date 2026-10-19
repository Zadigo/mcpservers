import logging
import pathlib
import sys

import redis
import turboenv

ENV = turboenv.TurboEnv()
ENV.load_envs(".env")

BASE_DIR = pathlib.Path(__file__).parent.absolute()

# DATA_DIR = ENV.path("DATA_DIR") or BASE_DIR / "data"
DATA_DIR = BASE_DIR / "data"

JSON_REGISTRY = DATA_DIR / "registry.json"

WEB_REGISTRY = DATA_DIR / "web_registry.parquet"


logging.basicConfig(level=logging.INFO, stream=sys.stderr)

logger = logging.getLogger("ifop")


def get_redis():
    redis_url = ENV.string("REDIS", "redis://localhost:6379/0")
    client = redis.from_url(redis_url)

    try:
        client.ping()
    except redis.ConnectionError:
        raise RuntimeError(f"Could not connect to Redis at {redis_url}")

    return client
