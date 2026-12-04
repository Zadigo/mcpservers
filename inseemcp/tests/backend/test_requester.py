import pytest

from backend._insee.utils import (
    MultiCriteriaSearchModel,
    RequesterV3,
    SearchModel,
)


class TestRequesterV3:
    def test_instance_creation(self):
        instance = RequesterV3()
        assert instance is not None
        assert instance.param == "siret"

    @pytest.mark.e2e
    async def test_search_siren(self, siren_number):
        instance = RequesterV3(param="siren")
        assert instance is not None
        assert instance.param == "siren"

        response = await instance(SearchModel(), url_param=siren_number)
        assert response is not None, f"Response should not be None: {instance.error}"
        assert "headers" in response
        assert "unitesLegales" in response
        assert response["headers"]["statut"] == 200


@pytest.mark.e2e
async def test_raises_error(api_request):
    with pytest.raises(ValueError):
        await api_request(MultiCriteriaSearchModel(q="something"), testing=True)


@pytest.mark.e2e
async def test_single_search(api_request):
    response = await api_request(SearchModel(), url_param="123556", testing=True)
    assert response["url"] == "https://api.insee.fr/api-sirene/3.11/siren/123556"


async def test_simple_requesterV3(api_request, mocked_request):
    response = await api_request(SearchModel())
    assert response is not None
