"""Tests for the camera and the interface."""
import tkinter as tk
from types import SimpleNamespace

import pytest

from gui import app as gui
from maths.matrix import Matrix
from services.camera import Camera
from services.particles import fringe_spacing_mm
from services.validation import defaults


def test_matmul():
    m = Matrix(2, 2)
    m.data = [[1, 2], [3, 4]]
    assert (m @ m).data == [[7, 10], [15, 22]]
    with pytest.raises(ValueError):
        m @ Matrix(3, 1)


def test_camera():
    camera = Camera()
    assert camera.project((0, 6, 0), 900, 600)[0] == pytest.approx(450)
    camera.orbit(999, 999, 999)
    assert (camera.azimuth, camera.elevation, camera.zoom) == (-10, 75, 2.5)
    assert fringe_spacing_mm(defaults()) == pytest.approx(10)


def test_app(monkeypatch):
    root = tk.Tk()
    app = gui.App(root)
    app.toggle()
    for _ in range(20):
        app.tick()
        root.update()
    assert app.hits
    app.press(SimpleNamespace(x=0, y=0))
    app.drag(SimpleNamespace(x=30, y=10))
    app.scroll(SimpleNamespace(num=4, delta=0))
    app.scroll(SimpleNamespace(num=5, delta=-1))
    for bad in ("", "abc", "nan", "-1", "1e999"):
        app.inputs["wavelength"].set(bad)
        app.apply()
        assert app.message.cget("text")
    app.reset()
    assert not app.message.cget("text") and not app.hits
    monkeypatch.setattr(gui, "MAX_HITS", 0)
    app.toggle()
    app.tick()
    assert not app.running
    monkeypatch.setattr(tk.Tk, "mainloop", lambda self: None)
    gui.main()
    root.destroy()


def test_wave_matches_screen():
    from services import wave
    tank = wave.WaveTank(defaults())
    tank.match_screen(defaults(), False)
    edge = wave.COLS - 1
    assert tank.rays[wave.ROWS // 2, edge][0] == pytest.approx(1)
    assert min(tank.rays[r, edge][0] for r in range(30, 38)) < 0.3
    tank.match_screen(defaults(), True)
    assert min(tank.rays[r, edge][0] for r in range(30, 38)) > 0.6
    assert abs(tank.matched_value(30, edge)) <= 0.7


def test_auto_apply():
    root = tk.Tk()
    app = gui.App(root)
    app.inputs["distance"].set("5")
    app.inputs["distance"].set("100")
    root.after(900, root.quit)
    root.mainloop()
    assert app.params["distance"] == 100
    app.inputs["distance"].set("200")
    app.apply()
    assert "too dense" in app.hint()
    root.destroy()
