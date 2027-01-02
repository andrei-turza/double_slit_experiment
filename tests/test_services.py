"""Tests for the services layer."""
import random

import pytest

from services import validation, wave
from services.particles import PhotonScreen, intensity


def test_defaults_are_valid():
    assert validation.validate(validation.defaults()) == validation.defaults()


@pytest.mark.parametrize("name,value", [
    ("wavelength", ""), ("wavelength", "abc"), ("wavelength", "nan"),
    ("wavelength", "inf"), ("wavelength", "-5"), ("rate", "1e9"),
    ("width", "50"),
])
def test_invalid_input(name, value):
    raw = validation.defaults()
    raw[name] = value
    with pytest.raises(ValueError):
        validation.validate(raw)


def test_interference_and_detector():
    p = validation.defaults()
    dark = p["wavelength"] * 1e-9 * p["screen"] / (2 * p["distance"] * 1e-6)
    assert intensity(0, p, False) == pytest.approx(1)
    assert intensity(dark, p, False) == pytest.approx(0, abs=1e-6)
    assert intensity(dark, p, True) > 0.4
    assert intensity(dark, p, False) == pytest.approx(intensity(-dark, p, False))


def test_photons():
    screen = PhotonScreen(validation.defaults(), rng=random.Random(1))
    assert len(screen.emit(100)) == sum(screen.counts) == 100
    assert PhotonScreen(validation.defaults()).emit(1)


def test_wave():
    tank = wave.WaveTank(validation.defaults())
    for _ in range(150):
        tank.step()
    assert tank.is_wall(0, wave.WALL)
    assert not tank.is_wall(min(tank.open_rows), wave.WALL)
    assert tank.current.data[0][wave.WALL] == 0
    values = [abs(v) for row in tank.current.data for v in row[wave.WALL + 1:]]
    assert 0 < max(values) < 10


def test_slit_distance_changes_wave_and_screen():
    near = validation.defaults()
    far = dict(near, distance=200.0)
    assert wave.WaveTank(near).open_rows != wave.WaveTank(far).open_rows
    assert PhotonScreen(near).curve != PhotonScreen(far).curve
