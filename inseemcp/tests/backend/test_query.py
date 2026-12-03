import pytest

from backend._insee import (
    condition_and,
    condition_or,
    condition_or_dict,
    condition_period,
    condition_to,
    inversion,
    key_value_pair,
    wild_card,
)
from models.base import BusinessColumnEnum


def test_condition_period():
    assert condition_period("someYear:2025") == "periode(someYear:2025)"


def test_condition_to():
    assert (
        condition_to("someYear:2025", "someYear:2026")
        == "[someYear:2025 TO someYear:2026]"
    )


def test_condition_or():
    assert (
        condition_or(BusinessColumnEnum.DENOMINATION_UNITE_LEGALE, "value1", "value2")
        == "denominationUniteLegale:value1 OR denominationUniteLegale:value2"
    )


def test_condition_and():
    assert (
        condition_and(BusinessColumnEnum.DENOMINATION_UNITE_LEGALE, "value1", "value2")
        == "denominationUniteLegale:value1 AND denominationUniteLegale:value2"
    )


def test_key_value_pair():
    assert (
        key_value_pair(BusinessColumnEnum.DENOMINATION_UNITE_LEGALE, "value")
        == "denominationUniteLegale:value"
    )


@pytest.mark.parametrize(
    "input,expected",
    [
        ("value*", "denominationUniteLegale:value*"),
        ("value", "denominationUniteLegale:value*"),
        ("MARANDONA", "denominationUniteLegale:MARANDONA*"),
        ("MARAND", "denominationUniteLegale:MARAND*"),
        ("ANDY", "denominationUniteLegale:ANDY*"),
        ("MARORA", "denominationUniteLegale:MARORA*"),
        ("ORNIKAR", "denominationUniteLegale:ORNIKAR*"),
        ("PARLOR", "denominationUniteLegale:PARLOR*"),
        ("lucie AND", None),
        ("AND lucie", None),
        (" ", "denominationUniteLegale:*"),
    ],
)
def test_wild_card(input: str, expected: str | None):
    if expected is not None:
        assert (
            wild_card(BusinessColumnEnum.DENOMINATION_UNITE_LEGALE, input) == expected
        )
    else:
        with pytest.raises(ValueError):
            wild_card(BusinessColumnEnum.DENOMINATION_UNITE_LEGALE, input)


def test_inversion():
    assert inversion("value") == "-value"


def test_condition_or_dict():
    result = condition_or_dict(
        {BusinessColumnEnum.DENOMINATION_UNITE_LEGALE: "some value"}
    )
    assert isinstance(result, str)
    assert result == "denominationUniteLegale:some value"
