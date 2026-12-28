import pytest

from mathlib.complex_number import ComplexNumber


def test_constructor_stores_values():
    number = ComplexNumber(2, 3.5)
    assert number.real == 2
    assert number.imaginary == 3.5


def test_default_imaginary_is_zero():
    assert ComplexNumber(4).imaginary == 0.0


@pytest.mark.parametrize("value", ["a", None, True, False])
def test_constructor_rejects_wrong_type(value):
    with pytest.raises(TypeError):
        ComplexNumber(value, 0)
    with pytest.raises(TypeError):
        ComplexNumber(0, value)


@pytest.mark.parametrize("value", [float("nan"), float("inf"), float("-inf")])
def test_constructor_rejects_non_finite(value):
    with pytest.raises(ValueError):
        ComplexNumber(value, 0)
    with pytest.raises(ValueError):
        ComplexNumber(0, value)


def test_add():
    first = ComplexNumber(1, 2)
    second = ComplexNumber(3, 4)

    result = first + second

    assert (result.real, result.imaginary) == (4, 6)
    assert (first.real, first.imaginary) == (1, 2)