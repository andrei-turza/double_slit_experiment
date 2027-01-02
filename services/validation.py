"""Validation of user input."""
import math

# name: (label, minimum, maximum, default)
LIMITS = {
    "wavelength": ("Wavelength (nm)", 380, 750, 500),
    "distance": ("Slit separation (µm)", 10, 200, 50),
    "width": ("Slit width (µm)", 2, 50, 10),
    "screen": ("Screen distance (m)", 0.2, 3, 1),
    "half_width": ("Screen half-width (mm)", 5, 200, 40),
    "rate": ("Photons per step", 1, 100, 10),
}


def defaults():
    """Return a dictionary with the default parameters."""
    return {name: float(item[3]) for name, item in LIMITS.items()}


def validate(raw):
    """Convert raw values (name -> text) to floats.

    Return the dictionary of floats or raise ValueError with a readable message.
    """
    values = {}
    for name, (label, low, high, _) in LIMITS.items():
        try:
            value = float(str(raw.get(name, "")).strip().replace(",", "."))
        except ValueError:
            raise ValueError(f"{label}: enter a number") from None
        if not math.isfinite(value) or not low <= value <= high:
            raise ValueError(f"{label}: value must be between {low} and {high}")
        values[name] = value
    if values["width"] >= values["distance"]:
        raise ValueError("Slit width must be smaller than slit separation")
    return values
