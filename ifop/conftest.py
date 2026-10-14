import json

import pytest

from models.base import StudyModel
from utils import DATA_DIR


@pytest.fixture
def registry_fixture():
    with open(DATA_DIR / 'registry.json') as f:
        yield json.load(f)


@pytest.fixture
def sample_study_model(registry_fixture):
    return StudyModel(**registry_fixture[0])
