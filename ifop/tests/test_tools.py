import datetime

import pytest

from components.tools.search import (
    get_web_study_by_title,
    list_studies_published_this_year,
    search_web_studies_by_date,
)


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
    result = await search_web_studies_by_date(**params)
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


async def test_list_studies_published_this_year():
    result = await list_studies_published_this_year()
    assert result is not None


async def test_get_web_study_by_title():
    result = await get_web_study_by_title("5ème Vague – Baromètre Mastercard – Digitalisation des TPE")
    assert result is not None
