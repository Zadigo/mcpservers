import datetime
import io
import json

import httpx2
import polars
from fastmcp.tools import tool
from mcp.types import CallToolResult, TextContent
from pydantic import BaseModel

from models.base import ListStudiesModel, PaginatedWebStudyModel, WebStudyModel
from utils import JSON_REGISTRY, WEB_REGISTRY


def paginate[T = BaseModel](df: polars.DataFrame, model: type[T], items: list[WebStudyModel], limit: int = 100, offset: int = 0) -> T:
    paginated_items = items[offset:offset + limit]

    return model(
        items=paginated_items,
        total=df.shape[0],
        search_count=len(items),
        limit=limit,
        offset=offset
    )


def parse_date(date_str: str) -> datetime.date:
    formats = [
        "%Y-%m-%d",
        "%d-%m-%Y",
        "%m/%d/%Y",
        "%d/%m/%Y",
        "%B %d, %Y",
        "%b %d, %Y",
    ]
    for fmt in formats:
        try:
            return datetime.datetime.strptime(date_str, fmt).date()
        except ValueError:
            continue
    raise ValueError(f"Date '{date_str}' is not in a recognized format.")


async def load_pdf(url: str) -> io.BytesIO:
    async with httpx2.AsyncClient() as client:
        response = await client.get(url, headers={'content-type': 'application/pdf'})
        response.raise_for_status()
        return io.BytesIO(response.content)


@tool
async def search_web_studies_by_title(
    title: str,
    abstract: str | None = None,
    year: int | None = None,
    date_min: str | None = None,
    date_max: str | None = None,
    limit: int = 100,
    offset: int = 0
) -> PaginatedWebStudyModel:
    """
    Search IFOP studies for entries whose title and optionally abstract match the 
    specified criteria.

    The search supports filtering by title, abstract, year, and date range.

    Use this tool when the user wants to find IFOP studies by their title and optionally abstract.

    The search uses a wildcard prefix match against the IFOP study
    titles. It can therefore return multiple studies whose titles match the supplied prefix.

    Args:
        title: The beginning of the study's title to search for. For example, "Climate" searches for studies whose titles begin with "Climate".
        abstract: Optional[str]: Optional abstract text to filter the studies by.
        year: Optional[int]: Optional publication year to filter the studies by.
        date_min: Optional[datetime.date | str]: Optional minimum publication date to filter the studies by.
        date_max: Optional[datetime.date | str]: Optional maximum publication date to filter the studies by.
        limit: int: Maximum number of results to return. The maximum allowed value is 100.
        offset: int: Number of results to skip before starting to collect the result set.

    Returns:
        A collection of matching IFOP study records. Each result may
        contain study information returned by the IFOP registry.

    Notes:
        - The search is case-insensitive and can be a full-text search or a prefix search.
        - Multiple studies may be returned for similar titles.
        - The search is performed against the study titles, abstracts, and other specified criteria.
        - An empty or very broad prefix may produce a large number of results.
    """
    initial_df = polars.read_parquet(WEB_REGISTRY)

    df = initial_df.filter(
        polars.col('title').str.to_lowercase().eq(title.lower()) |
        polars.col('title').str.to_lowercase().str.contains(title.lower())
    )

    if bool(abstract):
        str_col = polars.col('abstract')
        df = df.filter(
            str_col.to_lowercase().eq(abstract.lower()) |
            str_col.to_lowercase().str.contains(abstract.lower())
        )

    if bool(year):
        df = df.filter(polars.col('year') == year)
    else:
        str_date = polars.col('date').str

        if date_min is not None:
            _date_min = parse_date(date_min)
            df = df.filter(str_date.to_date() >= _date_min)

        if date_max is not None:
            _date_max = parse_date(date_max)
            df = df.filter(str_date.to_date() <= _date_max)

    json_data = json.loads(df.write_json())
    json_models = [WebStudyModel(**item) for item in json_data]
    return paginate(initial_df, PaginatedWebStudyModel, json_models, limit=limit, offset=offset)


# @tool
# async def analyze_web_study(title: str) -> TextContent:
#     df = polars.read_parquet(WEB_REGISTRY)
#     df = df.filter(polars.col('title').str.to_lowercase().eq(title.lower()))

#     url = df.select(polars.col('pdf_url')).to_series()[0]
#     pdf_content = await load_pdf(url)

#     reader = PdfReader(pdf_content)
#     return WebStudyInfoModel(
#         number_of_pages=reader.getNumPages()
#     )


# @tool
# async def read_web_study(title: str, page: int = 0) -> TextContent:
#     df = polars.read_parquet(WEB_REGISTRY)
#     df = df.filter(polars.col('title').str.to_lowercase().eq(title.lower()))

#     url = df.select(polars.col('pdf_url')).to_series()[0]
#     pdf_content = await load_pdf(url)

#     # PyPDF 2
#     # reader = PdfReader(pdf_content)
#     # text = ""

#     # if 0 <= page < len(reader.pages):
#     #     text += reader.pages[page].extract_text() or ""

#     # pymupdf
#     buffer = io.BytesIO()
#     reader = pymupdf.open(stream=pdf_content)
#     for item in reader:
#         text = item.get_text().encode("utf8")
#         buffer.write(text)

#     buffer.seek(0)

#     # Start a background task to save the PDF to S3

#     return TextContent(text=buffer.read())


@tool
async def search_web_studies_by_date(
    date_min: str,
    date_max: str | None = None,
    limit: int = 100,
    offset: int = 0
) -> PaginatedWebStudyModel:
    """
    Search IFOP studies for entries whose publication date falls within the 
    specified date range and optionally match the abstract.

    The search supports filtering by title, abstract, year, and date range.

    Use this tool when the user wants to find IFOP studies by their title and optionally abstract.

    The search filters studies based on their publication dates and optionally abstracts. It can therefore return 
    multiple studies whose publication dates fall within the specified range.

    Args:
        date_min: Optional[datetime.date | str]: Optional minimum publication date to filter the studies by.
        date_max: Optional[datetime.date | str]: Optional maximum publication date to filter the studies by.
        limit: int: Maximum number of results to return. The maximum allowed value is 100.
        offset: int: Number of results to skip before starting to collect the result set.

    Returns:
        A collection of matching IFOP study records. Each result may
        contain study information returned by the IFOP registry.

    Notes:
        - The search is case-insensitive and can be a full-text search or a prefix search.
        - Multiple studies may be returned for similar publication dates.
        - The search is performed against the study titles, abstracts, and other specified criteria.
        - An empty or very broad prefix may produce a large number of results.
    """
    initial_df = polars.read_parquet(WEB_REGISTRY)
    str_date = polars.col('date').str

    _date_min = parse_date(date_min)
    df = initial_df.filter(str_date.to_date() >= _date_min)

    if date_max is not None:
        _date_max = parse_date(date_max)
        df = df.filter(str_date.to_date() <= _date_max)

    json_data = json.loads(df.write_json())
    json_models = [WebStudyModel(**item) for item in json_data]
    return paginate(df, PaginatedWebStudyModel, json_models, limit=limit, offset=offset)


@tool
async def get_web_study_by_title(title: str) -> WebStudyModel:
    """
    Retrieve a web study by its title.

    IMPORTANT: If you need to expand the search beyond the current title,
    use the "search_web_studies_by_title" which can help you use the abstract
    and other relevant fields to perform a more comprehensive search. Resort
    to this when you need to encourage finding studies based off some possible 
    keywords or partial information.

    Args:
        title: str: The title of the web study to retrieve.

    Returns:
        WebStudyModel: The web study matching the given title.

    Notes:
        - The search is case-insensitive.
        - If multiple studies match the title, an error is returned indicating ambiguity.
        - If no study matches the title, an error is returned indicating that no study was found.
        - When the prompt is ambiguous, ask for the query to be narrowed down to refine the results.
        - Encourage using dates, years, or other specific details to narrow down the search results.
    """
    df = polars.read_parquet(WEB_REGISTRY)
    df = df.filter(polars.col('title').str.to_lowercase().eq(title.lower()))

    if df.is_empty():
        return CallToolResult(
            content=[
                TextContent(
                    type="text",
                    text=f"Error: No web study found matching the title '{title}'. Available entries might vary."
                )
            ],
            is_error=True
        )

    json_data = json.loads(df.write_json())
    if not json_data:
        return CallToolResult(
            content=[
                TextContent(
                    type="text", text="Error: Failed to process internal JSON payload."
                )
            ],
            is_error=True
        )

    if len(json_data) > 1:
        return CallToolResult(
            content=[
                TextContent(
                    type="text",
                    text=f"Error: Ambiguous request. Found {len(json_data)} matches for title '{title}'. Please refine your query."
                )
            ],
            is_error=True
        )

    return WebStudyModel(**json_data[0])


@tool
async def get_study(title: str, author: str | None = None, description: str | None = None, year: int | None = None) -> list[WebStudyModel]:
    df = polars.read_json(JSON_REGISTRY)
    df = df.filter(
        polars.col('title').str.to_lowercase().eq(title.lower()) |
        polars.col('title').str.to_lowercase().str.contains(title.lower())
    )

    def parse_year(date_str: str) -> int:
        return datetime.datetime.strptime(date_str, "%Y-%m-%d").year

    df['year'] = df['date'].map_elements(parse_year)

    if author is not None:
        df = df.filter(
            polars.col('author').str.to_lowercase().eq(author.lower())
        )

    if description is not None:
        df = df.filter(
            polars.col('description').str.to_lowercase().eq(description.lower()) |
            polars.col('description').str.to_lowercase(
            ).str.contains(description.lower())
        )

    if year is not None:
        df = df.filter(polars.col('year') == year)

    str_data = df.write_json()
    json_data = json.loads(str_data)

    return [WebStudyModel(**item) for item in json_data]


@tool
def list_web_studies(limit: int = 100, offset: int = 0) -> ListStudiesModel:
    """
    List all available studies with pagination support.

    Args:
        limit (int): The maximum number of studies to return. Defaults to 100.
        offset (int): The number of studies to skip before starting to collect the result set. Defaults to 0.

    Returns:
        ListStudiesModel: A model containing the list of studies and pagination information.
    """
    initial_df = polars.read_parquet(WEB_REGISTRY)
    df = initial_df.select(polars.col('title'), polars.col('pdf_url'))
    df = df.sort('title')

    str_data = df.write_json()
    json_data = json.loads(str_data)

    return paginate(initial_df, ListStudiesModel, json_data, limit=limit, offset=offset)


@tool
def number_of_studies() -> int:
    """
    Get the total number of available studies.

    Returns:
        int: The total number of available studies.
    """
    initial_df = polars.read_parquet(WEB_REGISTRY)
    return initial_df.height


@tool
async def list_studies_published_this_year(limit: int = 100, offset: int = 0) -> PaginatedWebStudyModel:
    """
    List the studies that were published this year, with pagination support.

    IMPORTANT: Use this this tool only when looking to find studies published in the current year.
    If the prompt requires additional information beyond the current year's studies, consider using other search 
    tools like the "search_web_studies_by_title" which allows searching for studies using titles or abstracts.

    ### Notes
        - The search is case-insensitive and can be a full-text search or a prefix search.
        - Multiple studies may be returned for similar publication dates.
        - The search is performed against the study titles, abstracts, and other specified criteria.
        - An empty or very broad prefix may produce a large number of results.

    Args:
        limit (int): The maximum number of studies to return. Defaults to 100.
        offset (int): The number of studies to skip before starting to collect the result set. Defaults to 0.

    Returns:
        PaginatedWebStudyModel: The paginated list of studies published this year.

    """
    d = datetime.datetime(datetime.datetime.now().year, 1, 1).date()
    return await search_web_studies_by_date(date_min=str(d), limit=limit, offset=offset)
