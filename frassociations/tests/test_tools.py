from components.tools.base import get_association_by_title


async def test_get_association_by_title():
    result = await get_association_by_title("a")
    assert result is not None
    assert len(result.results) > 0
