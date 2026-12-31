import pytest

from mathlib.grid import Grid3D
from mathlib.laplacian import laplacian


@pytest.mark.parametrize("cell", [
    (0, 1, 1), (2, 1, 1), (1, 0, 1), (1, 2, 1), (1, 1, 0), (1, 1, 2),
])
def test_each_neighbour_counts(cell):
    grid = Grid3D(3, 3, 3)
    grid.set(*cell, 1.0)
    assert laplacian(grid, 1, 1, 1, 1.0) == 1.0


def test_center_and_dx():
    grid = Grid3D(3, 3, 3)
    grid.set(1, 1, 1, 1.0)
    assert laplacian(grid, 1, 1, 1, 0.5) == -24.0


def test_rejects_border_point():
    with pytest.raises(IndexError):
        laplacian(Grid3D(3, 3, 3), 0, 1, 1, 1.0)


def test_rejects_wrong_grid():
    with pytest.raises(TypeError):
        laplacian([], 1, 1, 1, 1.0)


@pytest.mark.parametrize("dx, error", [
    ("a", TypeError), (True, TypeError),
    (0, ValueError), (-1.0, ValueError), (float("nan"), ValueError),
])
def test_rejects_bad_dx(dx, error):
    with pytest.raises(error):
        laplacian(Grid3D(3, 3, 3), 1, 1, 1, dx)