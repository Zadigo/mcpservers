from typing import Any

from pydantic import BaseModel, Field

from backend._inpi.models import InpiSearchEnterpriseModel
from backend._universities.utils import BaseRequest
from typings import TypeDataReturn
from utils import environ


class SearchQuery(BaseModel):
    pageSize: int | None = Field(default=20, ge=1, le=100)
    page: int | None = Field(default=1, ge=1)
    activitySectors: str | None = Field(default=None)
    companyName: str | None = Field(default=None)
    siren: list[str] | None = Field(default=None)
    zipCodes: list[str] | None = Field(default=None)

    def model_dump(self, **kwargs: Any):
        # The official APi expects array parameters to be suffixed with []
        # when in python cannot have keys with square brackets directly, therefore,
        # we need to manually append '[]' to the keys for array parameters
        data = super().model_dump(**kwargs)
        expected_query: dict[str, Any] = {}
        for key, value in data.items():
            if key == "siren":
                expected_query["siren[]"] = value
                continue

            if key == "zipCodes":
                expected_query["zipCodes[]"] = value
                continue

            expected_query[key] = value
        return expected_query


class InpiRequest(BaseRequest[InpiSearchEnterpriseModel]):
    """A request that adds additional context to a main search for an
    INPI enterprise with the INSEE database."""

    model = InpiSearchEnterpriseModel

    def __init__(self, auth_token: str | None = None):
        super().__init__()
        self.auth_token = auth_token

    async def __call__(
        self, headers: dict[str, str] | None = None, query: SearchQuery | None = None
    ) -> TypeDataReturn:
        environ_secret = environ.string("INPI_SECRET", default=self.auth_token)
        headers = headers or {}
        headers.update({"authorization": f"Bearer {environ_secret}"})
        return await super().__call__(headers=headers, query=query)


class SearchCompanies(InpiRequest):
    base_url = "https://registre-national-entreprises.inpi.fr/api/companies"
