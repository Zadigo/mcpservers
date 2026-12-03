import json
from collections.abc import Sequence

from fastmcp.tools import tool

from backend._inpi.models import (
    InpiLoginModel,
    InpiQueryModel,
    InpiSearchEnterpriseModel,
)
from backend._inpi.utils import InpiRequest
from backend.utils import api_login
from utils import environ, get_redis


@tool
async def search_inpi_database_by_siren(
    siren: list[str],
    zip_codes: list[str] | None = None,
    page: int = 1,
    company_name: str | None = None,
) -> Sequence[InpiSearchEnterpriseModel]:
    db = get_redis()

    storage_key = "mcpservers:insee_auth_token"
    auth_token = db.get(storage_key)
    if auth_token is None:
        credentials = {
            "username": environ.string("INPI_USERNAME"),
            "password": environ.string("INPI_PASSWORD"),
        }

        response = api_login(
            "https://registre-national-entreprises.inpi.fr/api/sso/login",
            credentials,
            InpiLoginModel,
        )

        db.set(storage_key, response.token)
        db.set("mcpservers:insee_cache", json.dumps(response.model_dump()).encode())

    instance = InpiRequest()
    query = InpiQueryModel(
        siren=siren,
        activitySectors=None,
        page=page,
        pageSize=20,
        zipCodes=zip_codes,
        companyName=company_name,
    )
    await instance(query=query)

    if instance._cached_response is None:
        return []

    json_response = instance.get_model(instance._cached_response.json())
    if json_response is None:
        return []

    if isinstance(json_response, (list, tuple)):
        return json_response

    json_response = [json_response]
    return json_response
