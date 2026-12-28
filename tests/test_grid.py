import pytest

from mathlib.grid import Grid3D


def test_set_changes_only_one_cell():
    grid = Grid3D(2, 3, 4)
    grid.set(1, 2, 3, 5.0)
    assert grid.get(1, 2, 3) == 5.0
    assert grid.get(0, 0, 0) == 0.0


@pytest.mark.parametrize("x, y, z", [(-1, 0, 0), (2, 0, 0), (0, 3, 0), (0, 0, 4)])
def test_rejects_bad_index(x, y, z):
    with pytest.raises(IndexError):
        Grid3D(2, 3, 4).get(x, y, z)


@pytest.mark.parametrize("size", [0, -3])
def test_rejects_bad_size(size):
    with pytest.raises(ValueError):
        Grid3D(size, 2, 2)

def test_rejects_non_int_size():
    with pytest.raises(TypeError):
        Grid3D(2.5, 2, 2)


def test_rejects_too_large_grid():
    with pytest.raises(ValueError):
        Grid3D(1000, 1000, 1000)


@pytest.mark.parametrize("value, error", [("a", TypeError), (float("nan"), ValueError)])
def test_rejects_bad_value(value, error):
    with pytest.raises(error):
        Grid3D(2, 2, 2).set(0, 0, 0, value)