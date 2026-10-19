import datetime

import pytest

from components.tools.search import search_web_studies


@pytest.mark.parametrize(
    "testcase,params",
    [
        (
            "title only",
            {
                "title": "élections",
                "year": None,
                "abstract": None,
                "date_min": None,
                "date_max": None,
                "limit": 100,
                "offset": 0
            }
        ),
        (
            "title and year",
            {
                "title": "élections",
                "year": 2006,
                "abstract": None,
                "date_min": None,
                "date_max": None,
                "limit": 100,
                "offset": 0
            }
        ),
        (
            "min year and max year",
            {
                "title": "élections",
                "year": None,
                "abstract": None,
                "date_min": str(datetime.datetime(2000, 1, 1).date()),
                "date_max": str(datetime.datetime(2006, 1, 1).date()),
                "limit": 100,
                "offset": 0
            }
        ),
    ]
)
async def test_search_studies(testcase, params):
    result = await search_web_studies(**params)
    assert result is not None


# @pytest.mark.parametrize(
#     "title",
#     [
#         "Enquête sur le pilotage des données RH"
#     ]
# )
# async def test_read_web_study(title):
#     result = await read_web_study(title=title, page=5)
#     assert result is not None
