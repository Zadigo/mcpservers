from fastmcp import Client
from fastmcp.tools import tool

TARGET_SERVER = "http://127.0.0.1:8001/mcp"


@tool
async def get_association_by_siret(siret: str):
    async with Client(TARGET_SERVER) as client:
        result = await client.call_tool("get_association_by_siret", {"siret": siret})
        return result.data
