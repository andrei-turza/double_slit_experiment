"""Own minimal linear algebra."""


class Matrix:
    """A dense matrix of floats."""

    def __init__(self, rows, cols):
        """Create a rows x cols zero matrix; both sizes must be positive."""
        if rows < 1 or cols < 1:
            raise ValueError("matrix size must be positive")
        self.rows, self.cols = rows, cols
        self.data = [[0.0] * cols for _ in range(rows)]

    def __add__(self, other):
        """Return the element-wise sum of two matrices of equal size."""
        if (self.rows, self.cols) != (other.rows, other.cols):
            raise ValueError("matrix sizes differ")
        result = Matrix(self.rows, self.cols)
        result.data = [[a + b for a, b in zip(x, y)]
                       for x, y in zip(self.data, other.data)]
        return result

    def scale(self, factor):
        """Return the matrix multiplied by a number."""
        result = Matrix(self.rows, self.cols)
        result.data = [[factor * a for a in row] for row in self.data]
        return result

    def __matmul__(self, other):
        """Return the matrix product self @ other; inner sizes must match."""
        if self.cols != other.rows:
            raise ValueError("matrix sizes differ")
        result = Matrix(self.rows, other.cols)
        result.data = [[sum(a * b for a, b in zip(row, col))
                        for col in zip(*other.data)] for row in self.data]
        return result
