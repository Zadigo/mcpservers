import pytest

from components.utils import paginate
from utils import FilesQueryset


def test_iter_load_files_queryset():
    instance = FilesQueryset()
    files = list(instance)

    assert isinstance(files, list)
    assert len(files) > 0


async def test_prefetch_files():
    instance = FilesQueryset()
    df = await instance.prefetch_files(limit=2)

    assert df is not None
    assert not df.is_empty()


@pytest.mark.parametrize(
    "limit,offset,values",
    [
        (2, 0, [i for i in range(100)]),
        (2, 2, [i for i in range(100)]),
        (2, 0, []),
        (2, 2, []),
        (2, 500, [i for i in range(100)]),
    ],
)
async def test_paginate(limit: int, offset: int, values: list[int]):
    paginated, _ = paginate(limit, offset, values)
    if offset == 2 and values:
        assert paginated == [2, 3]
    elif offset == 0 and values:
        assert paginated == [0, 1]
    elif offset == 500 or not values:
        assert paginated == []
