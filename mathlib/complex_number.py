import math
class ComplexNumber:
    def __init__(self, real, imaginary = 0.0):
        if not isinstance(real, (int, float)) or isinstance (real, bool):
            raise TypeError("real must be a number")
        if not math.isfinite(real):
            raise ValueError("real must be finite")
        if not isinstance(imaginary, (int, float)) or isinstance (imaginary, bool):
            raise TypeError("imaginary must be a number")
        if not math.isfinite(imaginary):
            raise ValueError("imaginary must be finite")
        self.real = real
        self.imaginary = imaginary

    def __add__(self, other):
        return ComplexNumber(self.real + other.real, self.imaginary + other.imaginary)