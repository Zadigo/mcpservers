import enum

import polars
from fastmcp.tools import tool

from components.utils import dataframe_to_models, paginate
from models.results import ResponseModel
from utils import FilesQueryset


class SortOptions(enum.Enum):
    CREATION_DATE = "date_creat"
    TITLE = "titre"


@tool
async def get_association_by_title(
    title: str,
    commune: str | None = None,
    siret: str | None = None,
    sort_by: SortOptions | None = SortOptions.CREATION_DATE,
    limit: int = 50,
    offset: int = 0,
) -> ResponseModel:
    """
    Return a list of association models matching its title. Additional
    search options include commune and SIRET number.

    Use this tool when the user is looking for assocations that match a
    specific title. The match can be an exact or partial match.

    Instructions
        * Prefer this tool for name searching an association by its title
        * When there is no certainty on where the association might be called or located
        * When looking to reduce a search by title and by "commune" location

    When to not use this tool:
        * For stricter searches, use `get_association_by_siret`

    Args:
        title (str): Title to filter the results.
        commune (str | None): Commune to filter the results.
        sort_by (SortOptions | None): Field to sort the results by.
        siret (str | None): SIRET number to filter the results.
        limit (int): Number of results to return.
        offset (int): Offset for pagination.
        siret (str | None): SIRET number to filter the results.

    Returns:
        ResponseModel: Response model containing the list of association models matching the search criteria.
    """
    instance = FilesQueryset()
    df = await instance.prefetch_files()

    # Filter by title if provided
    if title is not None:
        df = df.filter(polars.col("titre").str.contains(title))

    # Filter by commune if provided
    if commune is not None:
        df = df.filter(polars.col("adrs_libcommune").str.contains(commune))

    # Filter by SIRET number if provided
    if siret is not None:
        df = df.filter(polars.col("siret").str.contains(siret))

    # Sorting
    if sort_by is not None:
        df = df.sort(by=sort_by.value)

    values, _ = paginate(limit=limit, offset=offset, values=dataframe_to_models(df))
    return ResponseModel(total=len(df), offset=offset, results=values)


@tool
async def get_association_by_siret(siret: str, offset: int = 0) -> ResponseModel:
    """
    Return a list of association models matching the given SIRET number.

    A SIRET number is a a unique 14-digit code used by the French government to
    identify a specific physical establishment of a business

    When to not use this tool:
    * For partial matches when looking for an association

    Args:
        siret (str): SIRET number to filter the results.
        offset (int): Offset for pagination.
    """
    instance = FilesQueryset()
    df = await instance.prefetch_files()

    df = df.filter(polars.col("siret").str.contains(siret))
    df = df.sort(by="titre")

    values, _ = paginate(offset=offset, values=dataframe_to_models(df))
    return ResponseModel(total=len(df), offset=offset, results=values)


@tool
async def get_associations_by_postal_code(postal_code: str) -> ResponseModel:
    """
    Return a list of association models matching the given postal code.

    A postal code is used to identify a specific geographic area for mail delivery
    and is a 5-digit number such as 75001.

    Instructions:
    * The postal code can be a five-digit number or,
    * A valid two-digit number representing the department code (e.g., 75 for Paris).

    When to use:
    * Roughly searching for association in a specific location

    When not use:
    * This tool might return a large quantity of data, prefer stricter location search with
      `get_association_by_title` when able

    Args:
        postal_code (str): Postal code to filter the results.
    """
    instance = FilesQueryset()
    df = await instance.prefetch_files()

    df = df.filter(polars.col("adrs_codepostal").str.contains(postal_code))
    df = df.sort(by="adrs_codepostal")

    values, _ = paginate(limit=50, offset=0, values=dataframe_to_models(df))
    return ResponseModel(total=df.titre.count(), offset=0, results=values)
