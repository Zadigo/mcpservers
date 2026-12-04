import logging
import pathlib
import sys

# import dotenv
import redis
from turboenv.main import TurboEnv

BASE_DIR = pathlib.Path(__file__).parent.absolute()

WORKSPACE_DIR = BASE_DIR / "workspace"

DATA_DIR = BASE_DIR / "data"

STATIC_DIR = BASE_DIR / "components" / "resources" / "static"

# dotenv.load_dotenv(BASE_DIR / ".env")

environ = TurboEnv()
environ.load_envs(".env")

environ.conditional("INSEE_API_KEY").to_not_be_empty()
environ.conditional("INSEE_API_KEY_V4").to_not_be_empty()

logging.basicConfig(level=logging.INFO, stream=sys.stderr)

logger = logging.getLogger("freselectedofficials")


def get_redis():
    redis_url = environ.string("REDIS", default="redis://localhost:6379/0")
    client = redis.from_url(redis_url)

    try:
        client.ping()
    except redis.ConnectionError:
        raise RuntimeError(f"Could not connect to Redis at {redis_url}")

    return client
