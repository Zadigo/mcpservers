from backend._inpi.models import InpiQueryModel, InpiSearchEnterpriseModel
from backend._universities.utils import BaseRequest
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
