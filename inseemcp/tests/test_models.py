from backend._bodacc.models import BodaccModel
from backend._universities.models import UniversityModel


async def test_university_models(json_universities):
    data = UniversityModel(**json_universities[0])
    assert data is not None
    assert isinstance(data, UniversityModel)


async def test_bodacc_model(json_bodacc):
    data = BodaccModel(**json_bodacc["results"][0])

    assert data is not None
    assert isinstance(data, BodaccModel)
