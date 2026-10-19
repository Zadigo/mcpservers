
from fastmcp.tools import tool

from backend.base import BodaccRequest
from models.bodacc import BodaccModel


@tool
async def search_bodacc_database_by_siren(siren: list[str]) -> BodaccModel | None:
    instance = BodaccRequest()
    await instance()
    
    if instance._cached_response is None:
        return None
    
    json_response = instance.get_model(instance._cached_response.json())
    return json_response
