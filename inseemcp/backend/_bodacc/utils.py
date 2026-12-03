from typing import Any

from backend._bodacc.models import (
    BodaccModel,
)
from backend._inpi.models import InpiQueryModel, InpiSearchEnterpriseModel
from backend.utils import BaseRequest
from typings import TypeDataReturn
from utils import environ


class InpiRequest(BaseRequest[InpiSearchEnterpriseModel]):
    """A request that adds additional context to a main search for an
    INPI enterprise with the INSEE database."""

    base_url = "https://registre-national-entreprises.inpi.fr/api/sso/login"
    model: type[InpiSearchEnterpriseModel] = InpiSearchEnterpriseModel

    async def __call__(
        self, headers: dict[str, str] | None = None, query: InpiQueryModel | None = None
    ) -> TypeDataReturn:
        headers = headers or {}
        headers.update({"authorization": f"Bearer {environ.string('INPI_SECRET')}"})
        return await super().__call__(headers=headers, query=query)


class BodaccRequest(BaseRequest[BodaccModel]):
    """A request that adds additional context to a main search for a
    Bodacc entry with the INSEE database."""

    base_url = "https://bodacc-datadila.opendatasoft.com/api/explore/v2.1/catalog/datasets/annonces-commerciales/records"
    model: type[BodaccModel] = BodaccModel

    def clean(self, data) -> list[dict[str, Any]]:
        if data is not None and isinstance(data, dict):
            return data["results"]
        return []
