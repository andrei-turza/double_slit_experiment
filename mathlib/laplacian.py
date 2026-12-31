import math

from mathlib.grid import Grid3D

MIN_DX = 1e-9
MAX_DX = 1e9


def laplacian(grid, x, y, z, dx):
    """Return the discrete Laplacian of the grid at an interior point.

    Args:
        grid (Grid3D): the wave field.
        x, y, z (int): coordinates of an interior point.
        dx (int or float): distance between neighbouring points.

    Raises:
        TypeError: if an argument has the wrong type.
        ValueError: if dx is outside [MIN_DX, MAX_DX] or is NaN.
        IndexError: if the point is outside the grid or on its border.
    """
    if not isinstance(grid, Grid3D):
        raise TypeError("grid must be a Grid3D")
    if not isinstance(dx, (int, float)) or isinstance(dx, bool):
        raise TypeError("dx must be a number")
    if not MIN_DX <= dx <= MAX_DX or math.isnan(dx):
        raise ValueError("dx is out of range")

    center = grid.get(x, y, z)
    neighbours = (
        grid.get(x - 1, y, z) + grid.get(x + 1, y, z)
        + grid.get(x, y - 1, z) + grid.get(x, y + 1, z)
        + grid.get(x, y, z - 1) + grid.get(x, y, z + 1)
    )
    return (neighbours - 6 * center) / dx ** 2