import io
import logging
import os
import pathlib
import sys
from pathlib import Path

import aiofiles
import polars
import redis
from dotenv import load_dotenv
from polars.datatypes.classes import String

import models

logging.basicConfig(level=logging.INFO, stream=sys.stderr)
logger = logging.getLogger("freselectedofficials")

CACHE_KEY = "frassociations"

BASE_DIR = Path(__file__).parent.absolute()

WORKSPACE = BASE_DIR / "workspace"

load_dotenv(BASE_DIR / ".env")


def get_redis():
    redis_url = os.getenv("REDIS", "redis://localhost:6379/0")
    client = redis.from_url(redis_url)

    try:
        client.ping()
    except redis.exceptions.ConnectionError:
        raise RuntimeError(f"Could not connect to Redis at {redis_url}")

    return client


class FilesQueryset:
    def __init__(self):
        self.source = pathlib.Path(WORKSPACE / "downloads")

        if not self.source.exists() and not self.source.is_dir():
            raise RuntimeError(f"Source directory {self.source} does not exist")

        self.files: list[models.FileInfo] = []
        self.cache_files_key: str = CACHE_KEY + ":files"
        self.cache_data_key: str = CACHE_KEY + ":data"

        self.column_types = {
            "adrs_repetition": "str",
            "adrs_codeinsee": "str",
            "adrg_codepostal": "str",
            "id_ex": "str",
            "siret": "str",
            "rup_mi": "str",
        }

    def __repr__(self):
        self.load_cache()
        return f"<FilesQueryset [{len(self.files)}]>"

    def __iter__(self):
        self.load_cache()
        return iter(self.files)

    def load_cache(self):
        db = get_redis()
        cache_count = db.scard(self.cache_files_key)

        if cache_count > 0:
            values = db.smembers(self.cache_files_key)
            json_values = [eval(value.decode("utf-8")) for value in values]
            self.files = [
                models.FileInfo(name=json_value["name"], path=json_value["path"])
                for json_value in json_values
            ]
            return self.files

        files = list(self.source.iterdir())
        for file in files:
            if file.is_file():
                self.files.append(models.FileInfo(name=file.name, path=file.as_posix()))

        db.sadd(self.cache_files_key, *[str(file.model_dump()) for file in self.files])
        return self.files

    async def prefetch_files(
        self, limit: int | None = None, clean_cache: bool = False
    ) -> polars.DataFrame:
        db = get_redis()

        if clean_cache:
            db.delete(self.cache_data_key)
            logger.info("Cache cleared for data")

        self.load_cache()

        cache = db.get(self.cache_data_key)
        if cache:
            buffer = io.BytesIO(cache)
            df = polars.read_json(buffer)
            return df

        dfs: list[polars.DataFrame] = []

        async def read_file(fileinfo: models.FileInfo):
            async with aiofiles.open(fileinfo.path, mode="r") as f:
                try:
                    content = await f.read()
                    df = polars.read_csv(
                        io.StringIO(content),
                        separator=";",
                        schema_overrides={
                            "adrs_codeinsee": String,
                            "adrg_codepostal": String,
                        },
                    )
                    logger.info(f"Read file {fileinfo.path} with {df.shape[0]} rows")
                except Exception as e:
                    logger.error(f"Error reading file {fileinfo.path}: {e}")
                else:
                    dfs.append(df)

        for i, file in enumerate(self.files):
            if limit is not None and i >= limit:
                break
            await read_file(file)

        df = polars.concat(dfs)
        db.set(self.cache_data_key, df.write_json())

        return df


# async def download_file(url: str):
#     async with httpx2.AsyncClient() as client:
#         response = await client.get(url)
#         response.raise_for_status()

#         buffer = io.BytesIO(response.content)
#         df = polars.read_csv(buffer)
#         df.write_parquet(WORKSPACE)
#         return df


# async def download_latest_file():
#     url = "https://www.data.gouv.fr/datasets/repertoire-national-des-associations?resource_id=3bff080b-7281-40bb-b9df-91b44be34b84&tab=metadata"
#     async with async_playwright() as p:
#         browser = await p.chromium.launch()
#         context = await browser.new_context()
#         page = await context.new_page()
#         await page.goto(url)

#         most_recent_link: Locator | None = None

#         sectionLoc = page.locator('aside[aria-label="Resources"]')
#         for link in await sectionLoc.locator("a").all():
#             href = await link.get_attribute("href")
#             if "zip" in href:
#                 continue
#             most_recent_link = link
#             break

#         if most_recent_link is not None:
#             await most_recent_link.click()

#         tabsLoc = page.locator('[class="tabs-sm"]')

#         stable_url: str | None = None

#         for link in await tabsLoc.locator("a").all():
#             href = await link.get_attribute("a")
#             if "zip" in href:
#                 continue

#         if stable_url is not None:
#             return
