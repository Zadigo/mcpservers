import pytest

from components.tools.inpi import search_inpi_database_by_siren


@pytest.mark.parametrize("siren", ("824644587",))
async def test_search_inpi_database_by_siren(siren: str):
    result = await search_inpi_database_by_siren([siren])
    assert result is not None
    assert len(result) > 0
