"""Tests for the maths framework."""
import pytest

from maths.complex_number import Complex
from maths.matrix import Matrix
from maths.pde import laplacian, wave_step


def test_complex():
    total = Complex(1, 2) + Complex(3, 4)
    product = Complex(1, 2) * Complex(3, 4)
    assert (total.re, total.im) == (4, 6)
    assert (product.re, product.im) == (-5, 10)
    assert Complex(3, 4).abs2() == 25
    assert Complex.phasor(0).re == 1


def test_matrix():
    m = Matrix(2, 2)
    m.data = [[1, 2], [3, 4]]
    assert (m + m).data == m.scale(2).data == [[2, 4], [6, 8]]
    with pytest.raises(ValueError):
        m + Matrix(1, 2)
    with pytest.raises(ValueError):
        Matrix(0, 1)


def test_pde():
    u = Matrix(3, 3)
    u.data[1][1] = 1
    assert laplacian(u).data[1][1] == -4
    assert wave_step(u, Matrix(3, 3), 0.5).data[1][1] == 1
    for bad in (0, 1):
        with pytest.raises(ValueError):
            wave_step(u, u, bad)
