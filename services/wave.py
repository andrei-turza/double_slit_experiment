"""2D wave passing through a double slit (illustrative grid, not to scale)."""
import math

from maths.matrix import Matrix
from maths.pde import wave_step
from services.particles import intensity

ROWS, COLS, WALL, COURANT = 60, 80, 25, 0.5
SPONGE = 8
Z0 = ROWS / 2
SOURCE_ROW, SOURCE_COL = ROWS // 2, 9


def to_cells(value, low, high, first, last):
    """Map value from [low, high] logarithmically to a whole number of cells."""
    share = math.log(value / low) / math.log(high / low)
    return round(first + share * (last - first))


class WaveTank:
    """Simulate the wave field on a grid with a wall containing two slits."""

    def __init__(self, params):
        """Build the field and wall from validated parameters."""
        length = to_cells(params["wavelength"], 380, 750, 8, 16)
        gap = to_cells(params["distance"], 10, 200, 8, 40)
        width = to_cells(params["width"], 2, 50, 1, 7)
        self.period = length / COURANT
        middle = ROWS // 2
        self.open_rows = set()
        for centre in (middle - gap // 2, middle + gap // 2):
            start = centre - width // 2
            self.open_rows.update(range(start, start + width))
        self.current = Matrix(ROWS, COLS)
        self.previous = Matrix(ROWS, COLS)
        self.time = 0

    def match_screen(self, params, detector):
        """Precompute the wave behind the wall from the screen's optical model.

        A straight ray from the middle of the wall gets the amplitude of the
        screen point it ends on, so dark rays end where no photons land.
        """
        self.rays = {}
        for i in range(ROWS):
            for j in range(WALL + 1, COLS):
                dx, dz = j - WALL, i - Z0
                x = dz * (COLS - WALL) / dx / Z0 * params["half_width"] * 1e-3
                amplitude = math.sqrt(intensity(x, params, detector))
                self.rays[i, j] = (amplitude, math.hypot(dx, dz))

    def matched_value(self, row, col):
        """Return the matched wave height at a cell behind the wall."""
        amplitude, radius = self.rays[row, col]
        cycles = self.time / self.period - radius / (self.period * COURANT)
        return 0.7 * amplitude * math.sin(2 * math.pi * cycles)

    def is_wall(self, row, col):
        """Tell whether a cell belongs to the wall."""
        return col == WALL and row not in self.open_rows

    def step(self):
        """Advance the simulation by one time step."""
        nxt = wave_step(self.current, self.previous, COURANT)
        self.time += 1
        source = math.sin(2 * math.pi * self.time / self.period)
        for i in range(ROWS):
            for j in range(COLS):
                # damping near all four edges limits reflections
                edge = max(SPONGE - i, SPONGE - (ROWS - 1 - i),
                           SPONGE - j, SPONGE - (COLS - 1 - j), 0)
                # absorb in front of the wall so reflections do not hide the rings
                if 0 < WALL - j <= 6 and i not in self.open_rows:
                    edge = max(edge, 7 - (WALL - j))
                nxt.data[i][j] *= 1 - 0.02 * edge
                if self.is_wall(i, j):
                    nxt.data[i][j] = 0.0
        # a point source makes circular waves, like a drop falling in water
        nxt.data[SOURCE_ROW][SOURCE_COL] = 4 * source
        self.previous, self.current = self.current, nxt
