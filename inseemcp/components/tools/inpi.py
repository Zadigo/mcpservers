import json
from collections.abc import Sequence
from typing import Any

import httpx2
import jwt
import pydantic
from fastmcp.tools import tool
from pydantic import BaseModel, ConfigDict, ValidationError

from backend._inpi.models import (
    InpiLoginModel,
    InpiSearchEnterpriseModel,
)
from backend._inpi.utils import SearchCompanies, SearchQuery
from utils import environ, get_redis


class JwtToken(pydantic.BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    exp: int | None = pydantic.Field(alias="exp", default=None)
    user_type: str | None = pydantic.Field(alias="userType", default=None)
    connection_type: str | None = pydantic.Field(alias="connectionType", default=None)
    userId: int | None = pydantic.Field(alias="userId", default=None)
    username: str | None = pydantic.Field(alias="username", default=None)
    firstname: str | None = pydantic.Field(alias="firstname", default=None)
    lastname: str | None = pydantic.Field(alias="lastname", default=None)
    access_token: str | None = pydantic.Field(alias="accessToken", default=None)
    refresh_token: str | None = pydantic.Field(alias="refreshToken", default=None)
    expires_in: int | None = pydantic.Field(alias="expiresIn", default=None)


def api_login[R = BaseModel, L = BaseModel](
    url: str, credentials: dict[str, Any], login_response: type[R]
) -> R:
    with httpx2.Client() as client:
        response = client.post(url, json=credentials)
        response.raise_for_status()

        try:
            auth_model = login_response(**response.json())
        except ValidationError as e:
            raise ValidationError(e)
        else:
            return auth_model


@tool
async def search_inpi_database_by_siren(
    siren: list[str],
    zip_codes: list[str] | None = None,
    page: int = 1,
    company_name: str | None = None,
) -> Sequence[InpiSearchEnterpriseModel]:
    db = get_redis()

    storage_key = "mcpservers:inpi_jwt_token"
    jwt_token = db.get(storage_key)
    if jwt_token is None:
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
        db.set("mcpservers:inpi_cache", json.dumps(response.model_dump()).encode())
        jwt_token = response.token
    else:
        if isinstance(jwt_token, bytes):
            jwt_token = jwt_token.decode()

    decoded_token = jwt.decode(jwt_token, options={"verify_signature": False})
    jwt_data = JwtToken(**decoded_token)
    if db.exists("mcpservers:inpi_access_token") == 0:
        db.set("mcpservers:inpi_refresh_token", jwt_data.refresh_token or b"")
        db.set(
            "mcpservers:inpi_access_token",
            jwt_data.access_token or b"",
            ex=jwt_data.expires_in,
        )
    else:
        # Refresh the access token
        pass

    instance = SearchCompanies(auth_token=jwt_token)
    query = SearchQuery(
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
