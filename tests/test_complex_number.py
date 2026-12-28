import pytest
import math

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

def test_add_rejects_other_type():
    with pytest.raises(TypeError):
        ComplexNumber(1, 2) + 5

def test_sub():
    result = ComplexNumber(5, 7) - ComplexNumber(2, 3)
    assert (result.real, result.imaginary) == (3, 4)


def test_mul():
    result = ComplexNumber(1, 2) * ComplexNumber(3, 4)
    assert (result.real, result.imaginary) == (-5, 10)


def test_truediv():
    result = ComplexNumber(-5, 10) / ComplexNumber(3, 4)
    assert result.real == pytest.approx(1)
    assert result.imaginary == pytest.approx(2)


def test_truediv_by_zero():
    with pytest.raises(ZeroDivisionError):
        ComplexNumber(1, 1) / ComplexNumber(0, 0)

def test_conjugate():
    number = ComplexNumber(3, 4)

    result = number.conjugate()

    assert (result.real, result.imaginary) == (3, -4)
    assert (number.real, number.imaginary) == (3, 4)

def test_modulus():
    assert ComplexNumber(3, 4).modulus() == 5

def test_exp():
    result = ComplexNumber(0, math.pi).exp()
    assert result.real == pytest.approx(-1)
    assert result.imaginary == pytest.approx(0, abs=1e-12)