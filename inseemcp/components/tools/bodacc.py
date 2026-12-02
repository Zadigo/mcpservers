from collections.abc import Sequence

from fastmcp.tools import tool

from backend._bodacc.models import BodaccModel
from backend._bodacc.utils import BodaccRequest


@tool
async def search_bodacc_database_by_siren(
    siren: list[str],
) -> Sequence[BodaccModel] | BodaccModel | None:
    instance = BodaccRequest()
    await instance()

    if instance._cached_response is None:
        return None

    json_response = instance.get_model(instance._cached_response.json())
    return json_response
