import json
from typing import Any
from unittest.mock import MagicMock, Mock, PropertyMock, patch

import aiofiles
import pytest

from backend._insee.utils import RequesterV3
from utils import BASE_DIR


@pytest.fixture
def siren_number():
    return "817759186"  # HEC


@pytest.fixture
def api_request():
    return RequesterV3()


@pytest.fixture
async def mockresponse():
    json_file = BASE_DIR / "tests" / "example_response.json"
    async with aiofiles.open(json_file, mode="r") as f:
        str_json = await f.read()
        content = json.loads(str_json)
    return content


@pytest.fixture
def mocked_request():
    with patch("backend.simple_requester.httpx2") as mhttpx2:
        mhttpx2.AsyncClient.__enter__ = PropertyMock(
            get=Mock(response=Mock(status_code=200, json=[]))
        )
        mhttpx2.AsyncClient.__aexit__ = PropertyMock()
        mock = MagicMock(
            spec=RequesterV3,
        )
        return mock


@pytest.fixture
async def mocked_lawyers():
    async with aiofiles.open(
        BASE_DIR / "tests" / "example_lawyers.json", mode="r"
    ) as f:
        str_json = await f.read()
        content = json.loads(str_json)
    return content


@pytest.fixture
async def json_bodacc():
    async with aiofiles.open(BASE_DIR / "tests" / "example_bodacc.json", mode="r") as f:
        str_json = await f.read()
        content = json.loads(str_json)
    return content


@pytest.fixture
async def json_universities() -> list[dict[str, Any]]:
    async with aiofiles.open(
        BASE_DIR / "tests" / "example_universities.json", mode="r"
    ) as f:
        str_json = await f.read()
        content = json.loads(str_json)
    return content
