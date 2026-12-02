import json
import pathlib
from collections.abc import Sequence

import polars

from backend._lawyers.models import LawyersModel
from utils import DATA_DIR


class FileQueryset:
    file_path: pathlib.Path = DATA_DIR.joinpath("lawyers-cleaned.parquet")

    def __init__(self):
        if not self.file_path.exists():
            raise FileNotFoundError(f"File not found: {self.file_path}")

    def _iterables(self, df: polars.DataFrame) -> Sequence[LawyersModel]:
        json_data = df.write_json()
        return [LawyersModel(**row) for row in json.loads(json_data)]

    def load_cache(self) -> polars.DataFrame:
        return polars.read_parquet(self.file_path)

    def get_by_siret(self, siret: str) -> Sequence[LawyersModel]:
        df = self.load_cache()
        df = df.filter(polars.col("cb_siret_siren") == siret)
        return self._iterables(df)

    def get_by_siren(self, siren: str) -> Sequence[LawyersModel]:
        df = self.load_cache()
        df = df.filter(polars.col("cb_siret_siren") == siren)
        return self._iterables(df)
