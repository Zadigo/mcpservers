import asyncio

import pytest

from backend._insee_v4.models import Etablissement, UniteLegale
from backend._insee_v4.utils import (
    EtablissementsPostBody,
    MultipleItemsResponse,
    Requester,
)


@pytest.mark.e2e
@pytest.mark.parametrize(
    "siret",
    ("", None, "824 644 587", "824644587", "82464458700027", "some-invalid-siret"),
)
async def test_request_legal_units_single_search(siret: str):
    instance = Requester("unites-legales")
    model = await instance(siret_or_siren=siret)

    if not bool(siret) or siret in [
        "824 644 587",
        "82464458700027",
        "some-invalid-siret",
    ]:
        assert instance.has_error
        assert model is None
        return

    assert model is not None
    assert isinstance(model, UniteLegale)
    await asyncio.sleep(5)


@pytest.mark.e2e
@pytest.mark.parametrize(
    "siren",
    ("", None, "824 644 587", "824644587", "82464458700027", "some-invalid-siren"),
)
async def test_request_etablissements_single_search(siren: str):
    instance = Requester("etablissements")
    model = await instance(siret_or_siren=siren)

    if not bool(siren) or siren in [
        "824 644 587",
        "824644587",
        "some-invalid-siren",
    ]:
        assert instance.has_error
        assert model is None
        return

    assert model is not None
    assert isinstance(model, Etablissement)
    await asyncio.sleep(5)


async def test_request_multiple_etablissements():
    instance = Requester("etablissements")
    models = await instance(search=EtablissementsPostBody(siren=["824644587"]))
    assert isinstance(models, MultipleItemsResponse)
