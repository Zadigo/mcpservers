from typing import Any

from backend.utils import BaseRequest, TypeDataReturn
from models.bodacc import BodaccModel
from models.inpi import InpiQueryModel, InpiSearchEnterpriseModel
from models.university import UniversityModel
from utils import environ


class UniversityRequest(BaseRequest[UniversityModel]):
    """A request that adds additional context to a main search for a
    SIREN or SIRET with the INSEE database."""

    base_url = "https://data.enseignementsup-recherche.gouv.fr/api/explore/v2.1/catalog/datasets/fr-esr-principaux-etablissements-enseignement-superieur/exports/json"
    model: type[UniversityModel] = UniversityModel

    def clean(self, data):
        if isinstance(data, list):
            list_values = [
                "siren",
                "siret",
                "identifiant_idref",
                "identifiant_ror",
                "identifiant_wikidata",
                "type_d_etablissement",
                "rna",
                "anciens_codes_uai",
            ]
            for item in data:
                for key, value in item.items():
                    if key in list_values:
                        if value is None:
                            continue

                        if not isinstance(value, list):
                            continue

                        item[key] = ",".join(value)

                    if key.startswith("inscrits_"):
                        if value is None:
                            continue

                        if isinstance(value, str):
                            try:
                                item[key] = int(value)
                            except ValueError, TypeError:
                                continue

                    if key == "coordonnees" and isinstance(value, dict):
                        item[key] = ",".join([str(v) for v in value.values()])
        return data


class BodaccRequest(BaseRequest[BodaccModel]):
    """A request that adds additional context to a main search for a
    Bodacc entry with the INSEE database."""

    base_url = "https://bodacc-datadila.opendatasoft.com/api/explore/v2.1/catalog/datasets/annonces-commerciales/records"
    model: type[BodaccModel] = BodaccModel

    def clean(self, data) -> list[dict[str, Any]]:
        if data is not None and isinstance(data, dict):
            return data["results"]
        return []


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


# class EstablishmentGeolocationData:
#     base_url = "https://static.data.gouv.fr/resources/geolocalisation-des-etablissements-du-repertoire-sirene-pour-les-etudes-statistiques/20261123-064215/geoloc-geolocalisationetablissement-sirene-pour-etudes-statistiques-parquet.parquet"
