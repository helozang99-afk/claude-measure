import pytest
from measure import convert


def test_cm_to_m():
    assert convert(100, "cm", "m") == 1.0


def test_m_to_cm():
    assert convert(1, "m", "cm") == 100


def test_km_to_m():
    assert convert(2, "km", "m") == 2000


def test_same_unit():
    assert convert(5, "m", "m") == 5


def test_unsupported_conversion():
    with pytest.raises(ValueError):
        convert(1, "kg", "km")
