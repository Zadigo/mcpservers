from collections.abc import Sequence

from fastmcp.tools import tool

from backend._lawyers.models import FrenchLawyerModel
from backend._lawyers.utils import FileQueryset


@tool
def get_lawyers_by_siret(siret: str) -> Sequence[FrenchLawyerModel]:
    """
    This is a supporting tool which role is to add additional context to the
    main establishment and legal unit tools.

    Use this tool when a search is successful and when the NAF of the establishment
    indicates a legal context where lawyers might be relevant. The NAF for legal
    activities is "69.10Z".

    Args:
        siret: The SIRET of the establishment to search for.

    Returns:
        A collection of matching lawyer records associated with the specified SIRET.

    Notes:
        - This tool is intended to provide additional context for establishments
          operating in a legal context.
        - The NAF code "69.10Z" corresponds to legal activities.
    """
    return FileQueryset().get_by_siret(siret)


@tool
def get_lawyers_by_siren(siren: str) -> Sequence[FrenchLawyerModel]:
    """
    This is a supporting tool which role is to add additional context to the
    main establishment and legal unit tools.

    Use this tool when a search is successful and when the NAF of the establishment
    indicates a legal context where lawyers might be relevant. The NAF for legal
    activities is "69.10Z".

    Args:
        siren: The SIREN of the legal unit to search for.

    Returns:
        A collection of matching lawyer records associated with the specified SIREN.

    Notes:
        - This tool is intended to provide additional context for establishments
          operating in a legal context.
        - The NAF code "69.10Z" corresponds to legal activities.
    """
    return FileQueryset().get_by_siren(siren)
