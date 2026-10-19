import pytest

from components.tools.search import read_web_study, search_web_studies


async def test_search_studies():
    result = await search_web_studies(title='élections')
    assert result is not None


@pytest.mark.parametrize(
    "title",
    [
        "Enquête sur le pilotage des données RH"
    ]
)
async def test_read_web_study(title):
    result = await read_web_study(title=title, page=5)
    assert result is not None
