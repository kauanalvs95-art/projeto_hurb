from decimal import Decimal

from app.services.conversion import convert

import pytest


def test_convert_brl_to_usd():
    result = convert(
        amount=Decimal("10"),
        from_rate=Decimal("5"),
        to_rate=Decimal("1"),
    )
    assert result == Decimal("2")

def test_convert_usd_to_brl():
    result = convert(
        amount = Decimal("10"),
        from_rate = Decimal("1"),
        to_rate = Decimal("5")
    )
    assert result == Decimal("50")


def test_convert_brl_to_eur():
    result = convert(
        amount=Decimal("10"),
        from_rate=Decimal("5"),
        to_rate=Decimal("0.8"),
    )
    assert result == Decimal("1.6")

def test_convert_from_rate_zero():
    with pytest.raises(ValueError):
        convert(
            amount=Decimal("10"),
            from_rate=Decimal("0"),
            to_rate=Decimal("1"),
        )