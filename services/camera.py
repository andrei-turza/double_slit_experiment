"""Perspective camera built on the project's own matrices."""
import math

from maths.matrix import Matrix

AZIMUTH = (-80, -10)
ELEVATION = (8, 75)
ZOOM = (0.5, 2.5)


def clamp(value, limits):
    """Return value restricted to the (low, high) limits."""
    return max(limits[0], min(limits[1], value))


class Camera:
    """Orbit camera looking at the origin."""

    def __init__(self):
        """Start from the default view."""
        self.azimuth, self.elevation, self.zoom = -50, 28, 1.0
        self.orbit(0, 0)

    def orbit(self, d_azimuth, d_elevation, factor=1.0):
        """Rotate by the given degrees and multiply the zoom; values are clamped."""
        self.azimuth = clamp(self.azimuth + d_azimuth, AZIMUTH)
        self.elevation = clamp(self.elevation + d_elevation, ELEVATION)
        self.zoom = clamp(self.zoom * factor, ZOOM)
        a, e = math.radians(self.azimuth), math.radians(self.elevation)
        yaw, pitch = Matrix(3, 3), Matrix(3, 3)
        yaw.data = [[-math.sin(a), 0, math.cos(a)], [0, 1, 0],
                    [math.cos(a), 0, math.sin(a)]]
        pitch.data = [[1, 0, 0], [0, math.cos(e), math.sin(e)],
                      [0, -math.sin(e), math.cos(e)]]
        self.basis = (pitch @ yaw).data

    def project(self, point, width, height):
        """Project a world point (x, y, z).

        Returns (screen_x, screen_y, depth) for a width x height viewport;
        a larger depth means farther from the viewer.
        """
        x, y, z = point
        right, up, depth = [a * x + b * y + c * z for a, b, c in self.basis]
        scale = self.zoom * min(width / 115, height / 90) * 220 / (220 + depth)
        return width / 2 + right * scale, height * 0.55 - (up - 6) * scale, depth
