from typing import Any

from backend._bodacc.models import BodaccModel
from backend.utils import BaseRequest


class BodaccRequest(BaseRequest[BodaccModel]):
    """A request that adds additional context to a main search for a
    Bodacc entry with the INSEE database."""

    base_url = "https://bodacc-datadila.opendatasoft.com/api/explore/v2.1/catalog/datasets/annonces-commerciales/records"
    model: type[BodaccModel] = BodaccModel

    def clean(self, data) -> list[dict[str, Any]]:
        if data is not None and isinstance(data, dict):
            return data["results"]
        return []
