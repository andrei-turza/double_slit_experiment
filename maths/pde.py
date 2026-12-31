"""Finite difference solver for the 2D wave equation u_tt = c^2 (u_xx + u_yy)."""
from maths.matrix import Matrix


def laplacian(u):
    """Return the 5-point discrete Laplacian of u (zero on the border)."""
    result = Matrix(u.rows, u.cols)
    d = u.data
    for i in range(1, u.rows - 1):
        for j in range(1, u.cols - 1):
            result.data[i][j] = (d[i - 1][j] + d[i + 1][j] + d[i][j - 1]
                                 + d[i][j + 1] - 4 * d[i][j])
    return result


def wave_step(current, previous, courant):
    """Return the next time level; courant = c*dt/dx must be in (0, 1/sqrt(2)]."""
    if not 0 < courant <= 0.5 ** 0.5:
        raise ValueError("unstable Courant number")
    return (current.scale(2) + previous.scale(-1)
            + laplacian(current).scale(courant ** 2))
