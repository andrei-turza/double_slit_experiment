import math


class Grid3D:
    """A 3D grid of real values, stored in a flat list."""

    MAX_CELLS = 1_000_000

    def __init__(self, nx, ny, nz):
        """Create a grid of zeros.

        Raises:
            TypeError: if a size is not an int.
            ValueError: if a size is not positive or the grid is too large.
        """
        for size in (nx, ny, nz):
            self._check_int(size)
            if size <= 0:
                raise ValueError("sizes must be positive")
        if nx * ny * nz > self.MAX_CELLS:
            raise ValueError("grid is too large")
        self.nx, self.ny, self.nz = nx, ny, nz
        self._data = [0.0] * (nx * ny * nz)

    @staticmethod
    def _check_int(number):
        """Raise TypeError if number is not an int (bool is rejected)."""
        if not isinstance(number, int) or isinstance(number, bool):
            raise TypeError("expected an integer")

    def _index(self, x, y, z):
        """Return the position of cell (x, y, z) in the flat list.

        Raises:
            TypeError: if an index is not an int.
            IndexError: if an index is out of range.
        """
        for index, size in ((x, self.nx), (y, self.ny), (z, self.nz)):
            self._check_int(index)
            if not 0 <= index < size:
                raise IndexError("index out of range")
        return x * self.ny * self.nz + y * self.nz + z

    def get(self, x, y, z):
        """Return the value of cell (x, y, z)."""
        return self._data[self._index(x, y, z)]

    def set(self, x, y, z, value):
        """Store a finite real value in cell (x, y, z).

        Raises:
            TypeError: if value is not a real number.
            ValueError: if value is NaN or infinite.
        """
        if not isinstance(value, (int, float)) or isinstance(value, bool):
            raise TypeError("value must be a number")
        if not math.isfinite(value):
            raise ValueError("value must be finite")
        self._data[self._index(x, y, z)] = value