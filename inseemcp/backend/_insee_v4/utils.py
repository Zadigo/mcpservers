import datetime
from typing import Literal

import httpx2
import pydantic

from backend._insee_v4.models import Etablissement, MultipleItemsResponse, UniteLegale
from backend.models import ResponseErrorModel
from utils import environ

AUTHORIZATION_HEADER: str = "X-INSEE-Api-Key-Integration"


class SearchModel(pydantic.BaseModel):
    champs: str | None = pydantic.Field(None, description="Field to search")


class BasePostBody(pydantic.BaseModel):
    siren: list[str] = pydantic.Field(default_factory=list)
    champs: list[str] = pydantic.Field(default_factory=list)
    nombre: int = pydantic.Field(default=20)
    curseur: str | None = pydantic.Field(default=None)
    afficherScore: bool = pydantic.Field(default=False)


class UniteLegalPostBody(BasePostBody):
    prenom1UniteLegale: list[str] = pydantic.Field(default_factory=list)
    prenom2UniteLegale: list[str] = pydantic.Field(default_factory=list)
    prenom3UniteLegale: list[str] = pydantic.Field(default_factory=list)
    prenom4UniteLegale: list[str] = pydantic.Field(default_factory=list)
    nomUniteLegale: list[str] = pydantic.Field(default_factory=list)
    nomUsageUniteLegale: list[str] = pydantic.Field(default_factory=list)
    activitePrincipaleUniteLegale: list[str] = pydantic.Field(default_factory=list)
    etatUniteLegale: list[str] = pydantic.Field(default_factory=list)
    statutDiffusionUniteLegale: list[str] = pydantic.Field(default_factory=list)
    dateCreationUniteLegale: list[str] = pydantic.Field(default_factory=list)
    categorieJuridiqueUniteLegale: list[str] = pydantic.Field(default_factory=list)
    unitePurgeeUniteLegale: list[str] = pydantic.Field(default_factory=list)
    dateNaissanceUniteLegale: list[str] = pydantic.Field(default_factory=list)
    codeCommuneNaissanceUniteLegale: list[str] = pydantic.Field(default_factory=list)
    codePaysNaissanceUniteLegale: list[str] = pydantic.Field(default_factory=list)
    sigleUniteLegale: list[str] = pydantic.Field(default_factory=list)
    denominationUniteLegale: list[str] = pydantic.Field(default_factory=list)
    dateDernierTraitementUniteLegale: list[str] = pydantic.Field(default_factory=list)


class PeriodeDate(pydantic.BaseModel):
    debut: datetime.date | None = None
    fin: datetime.date | None = None


class PeriodeDateTime(pydantic.BaseModel):
    debut: datetime.datetime | None = None
    fin: datetime.datetime | None = None


class EtablissementsPostBody(BasePostBody):
    siret: list[str] = pydantic.Field(default_factory=list)
    activitePrincipaleEtablissement: list[str] = pydantic.Field(default_factory=list)
    etatEtablissement: list[str] = pydantic.Field(default_factory=list)
    statutDiffusionEtablissement: list[str] = pydantic.Field(default_factory=list)
    dateCreationEtablissement: PeriodeDate | None = None
    appellationsEtablissement: list[str] = pydantic.Field(default_factory=list)
    complementAdresseEtablissement: list[str] = pydantic.Field(default_factory=list)
    numeroVoieEtablissement: list[str] = pydantic.Field(default_factory=list)
    indiceRepetitionEtablissement: list[str] = pydantic.Field(default_factory=list)
    numeroVoieFinEtablissement: list[str] = pydantic.Field(default_factory=list)
    typeVoieEtablissement: list[str] = pydantic.Field(default_factory=list)
    libelleVoieEtablissement: list[str] = pydantic.Field(default_factory=list)
    libelleCommuneEtablissement: list[str] = pydantic.Field(default_factory=list)
    libellePaysEtrangerEtablissement: list[str] = pydantic.Field(default_factory=list)
    codeOfficielGeographiqueEtablissement: list[str] = pydantic.Field(
        default_factory=list
    )
    codePostalEtablissement: list[str] = pydantic.Field(default_factory=list)
    etablissementSiege: bool = pydantic.Field(default=True)
    dateDernierTraitementEtablissement: PeriodeDateTime | None = None


class Requester:
    base_url: str = "https://api.insee.fr/api-sirene/4/{final_path}"
    search_url = "etat-courant/{resource}/{value}"

    def __init__(
        self, resource: Literal["unites-legales", "etablissements"] = "unites-legales"
    ):
        self.single_search: bool = True
        self._final_url: str = ""
        self.resource = resource
        self.error: ResponseErrorModel | None = None
        self._cached_response: httpx2.Response | None = None

    def __repr__(self) -> str:
        return f"<{self.__class__.__name__}: [{self._final_url}]>"

    async def __call__(
        self,
        *,
        search: UniteLegalPostBody | EtablissementsPostBody | None = None,
        siret_or_siren: str | None = None,
    ) -> (
        UniteLegale
        | Etablissement
        | MultipleItemsResponse[UniteLegale]
        | MultipleItemsResponse[Etablissement]
        | None
    ):
        """Sends a request to the INSEE API based on the search model and URL parameter.

        Args:
            search (MultiCriteriaSearchModel | None): The search model containing the post body parameters.
            siret_or_siren (str | None): The URL parameter for single search. Required if single_search is True, otherwise ignored.
            testing (bool): If True, returns the URL and headers without making the actual request.

        Returns:
            UniteLegale | Etablissement | MultipleItemsResponse[UniteLegale] | MultipleItemsResponse[Etablissement]: The response model from the INSEE API.
        """

        api_key: str = environ.string("INSEE_API_KEY_V4")
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
            AUTHORIZATION_HEADER: api_key,
        }

        if siret_or_siren is not None and search is not None:
            raise ValueError(
                "Cannot do both multicriteria search and single search at the same time"
            )

        if bool(search) and isinstance(
            search, (UniteLegalPostBody, EtablissementsPostBody)
        ):
            self.single_search = False

        self._final_url = self.url(siret_or_siren=siret_or_siren)
        async with httpx2.AsyncClient() as client:
            if bool(search) and not self.single_search:
                response = await client.post(
                    self._final_url,
                    headers=headers,
                    json=search.model_dump(),
                    timeout=30,
                )
            else:
                response = await client.get(
                    self._final_url, headers=headers, timeout=30
                )

            # Handle different HTTP response status codes
            match response.status_code:
                case 500:
                    self.error = ResponseErrorModel(
                        status_code=500,
                        content=f"Internal server error: {response.content}",
                    )
                    return None

                case 404:
                    self.error = ResponseErrorModel(
                        status_code=404,
                        content="The requested resource was not found",
                        json_content=response.json(),
                    )
                    return None

                case 200:
                    self._cached_response = response

                    if self.single_search:
                        if self.resource == "unites-legales":
                            return UniteLegale(**response.json())

                        if self.resource == "etablissements":
                            return Etablissement(**response.json())
                    else:
                        if self.resource == "unites-legales":
                            return MultipleItemsResponse[UniteLegale].model_validate(
                                response.json()
                            )
                        if self.resource == "etablissements":
                            return MultipleItemsResponse[Etablissement].model_validate(
                                response.json()
                            )

                case _:
                    self.error = ResponseErrorModel(
                        status_code=response.status_code,
                        content=f"Unexpected status code: {response.content}",
                    )
                    return None

    @property
    def has_error(self):
        return self.error is not None

    def url(
        self,
        siret_or_siren: str | None = None,
    ):
        if siret_or_siren is None:
            pass

        if not self.single_search:
            siret_or_siren = "multicritere"

        path = self.search_url.format(resource=self.resource, value=siret_or_siren)
        return self.base_url.format(final_path=path.strip("/"))
