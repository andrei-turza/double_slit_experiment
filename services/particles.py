"""Screen intensity (Fraunhofer) and random photon hits."""
import bisect
import itertools
import math
import random

from maths.complex_number import Complex

BINS = 200


def intensity(x, p, detector):
    """Return relative intensity at x metres from the screen centre.

    p holds validated parameters. With a detector the two slit intensities
    are added (no interference); otherwise the amplitudes are added.
    """
    sine = x / math.hypot(x, p["screen"])
    k = math.pi * sine / (p["wavelength"] * 1e-9)
    beta = k * p["width"] * 1e-6
    envelope = math.sin(beta) / beta if beta else 1.0
    half_phase = k * p["distance"] * 1e-6
    a = Complex(envelope / 2) * Complex.phasor(half_phase)
    b = Complex(envelope / 2) * Complex.phasor(-half_phase)
    if detector:
        return a.abs2() + b.abs2()
    return (a + b).abs2()


class PhotonScreen:
    """Histogram of photon hits on the screen."""

    def __init__(self, params, detector=False, rng=None):
        """Prepare the probability distribution for the given parameters."""
        half = params["half_width"] * 1e-3
        step = 2 * half / BINS
        self.curve = [intensity(-half + (i + 0.5) * step, params, detector)
                      for i in range(BINS)]
        self.cumulative = list(itertools.accumulate(self.curve))
        self.counts = [0] * BINS
        self.rng = rng or random.Random()

    def emit(self, number):
        """Add number random hits and return their bin indexes."""
        hits = []
        for _ in range(number):
            target = self.rng.random() * self.cumulative[-1]
            index = bisect.bisect_right(self.cumulative, target)
            self.counts[index] += 1
            hits.append(index)
        return hits


def fringe_spacing_mm(p):
    """Return the distance between bright fringes, lambda*L/d, in millimetres."""
    return p["wavelength"] * 1e-9 * p["screen"] / (p["distance"] * 1e-6) * 1000
