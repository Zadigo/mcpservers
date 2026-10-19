import datetime
import json

import httpx2
import polars
from fastmcp.tools import tool
from mcp.types import TextContent

from models.base import PaginatedWebStudyModel, WebStudyModel
from utils import JSON_REGISTRY, WEB_REGISTRY


def paginate(items: list[WebStudyModel], limit: int = 100, offset: int = 0) -> PaginatedWebStudyModel:
    total = len(items)
    paginated_items = items[offset:offset + limit]

    return PaginatedWebStudyModel(
        items=paginated_items,
        total=total,
        limit=limit,
        offset=offset
    )


async def load_pdf(url: str) -> bytes:
    async with httpx2.AsyncClient() as client:
        response = await client.get(url)
        response.raise_for_status()
        return response.content


@tool
async def search_web_studies(
    title: str,
    abstract: str | None = None,
    year: int | None = None,
    date_min: datetime.date | None = None,
    date_max: datetime.date | None = None,
    limit: int = 100,
    offset: int = 0
) -> PaginatedWebStudyModel:
    df = polars.read_parquet(WEB_REGISTRY)

    df = df.filter(
        polars.col('title').str.to_lowercase().eq(title.lower()) |
        polars.col('title').str.to_lowercase().str.contains(title.lower())
    )

    if abstract is not None:
        df = df.filter(
            polars.col('abstract').str.to_lowercase().eq(abstract.lower()) |
            polars.col('abstract').str.to_lowercase(
            ).str.contains(abstract.lower())
        )

    if year is not None:
        df = df.filter(polars.col('year') == year)

    if date_min is not None:
        df = df.filter(polars.col('date', polars.Date).ge(date_min))

    if date_max is not None:
        df = df.filter(polars.col('date', polars.Date).le(date_max))

    json_data = json.loads(df.write_json())
    json_models = [WebStudyModel(**item) for item in json_data]
    return paginate(json_models, limit=limit, offset=offset)


@tool
async def read_web_study(title: str) -> TextContent:
    df = polars.read_parquet(WEB_REGISTRY)
    df = df.filter(polars.col('title').str.to_lowercase().eq(title.lower()))

    url = df.select(polars.col('pdf_url')).to_series()[0]
    pdf_content = await load_pdf(url)

    # Start a background task to save the PDF to S3
    return TextContent(text=pdf_content)


@tool
async def get_web_study(title: str) -> WebStudyModel:
    df = polars.read_parquet(WEB_REGISTRY)
    df = df.filter(polars.col('title').str.to_lowercase().eq(title.lower()))

    json_data = json.loads(df.write_json())
    if not json_data:
        return None
    return WebStudyModel(**json_data[0])


@tool
async def get_study(title: str, author: str | None = None, description: str | None = None, year: int | None = None) -> list[WebStudyModel]:
    df = polars.read_json(JSON_REGISTRY)
    df = df.filter(polars.col('title').str.to_lowercase().eq(title.lower()) |
                   polars.col('title').str.to_lowercase().str.contains(title.lower()))

    def parse_year(date_str: str) -> int:
        return datetime.datetime.strptime(date_str, "%Y-%m-%d").year

    df['year'] = df['date'].map_elements(parse_year)

    if author is not None:
        df = df.filter(polars.col('author').str.to_lowercase().eq(
            author.lower()))

    if description is not None:
        df = df.filter(polars.col('description').str.to_lowercase().eq(description.lower()) |
                       polars.col('description').str.to_lowercase().str.contains(description.lower()))

    if year is not None:
        df = df.filter(polars.col('year') == year)

    str_data = df.write_json()
    json_data = json.loads(str_data)

    # return [StudyModel(**item) for item in json_data]
