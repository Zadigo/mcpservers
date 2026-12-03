import pytest

from components.tools.lawyers import FileQueryset


@pytest.fixture
def instance():
    return FileQueryset()


def test_model_validation(instance: FileQueryset):
    df = instance.load_cache()
    assert df is not None


def test_file_queryset(instance: FileQueryset):
    df = instance.load_cache()
    assert df is not None
    assert not df.is_empty()


def test_get_by_siren(instance: FileQueryset):
    siren = "988689832"
    results = instance.get_by_siren(siren)
    assert results is not None
    assert isinstance(results, list)
