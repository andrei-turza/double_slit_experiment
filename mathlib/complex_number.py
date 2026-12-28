import math
class ComplexNumber:
    def __init__(self, real, imaginary = 0.0):
        """Initialize a complex number from its real and imaginary parts."""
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
        """Return the sum of this number and another complex number."""
        if not isinstance(other, ComplexNumber):
            return NotImplemented
        return ComplexNumber(self.real + other.real, self.imaginary + other.imaginary)

    def __sub__(self, other):
        """Return the difference between this number and another complex number."""
        if not isinstance(other, ComplexNumber):
            return NotImplemented
        return ComplexNumber(self.real - other.real, self.imaginary - other.imaginary)

    def __mul__(self, other):
        """Return the product of this number and another complex number."""
        if not isinstance(other, ComplexNumber):
            return NotImplemented
        return ComplexNumber(self.real * other.real - self.imaginary * other.imaginary, self.real * other.imaginary + self.imaginary * other.real)

    def __truediv__(self, other):
        """Return the quotient, raising ZeroDivisionError if the divisor is zero."""
        if not isinstance(other, ComplexNumber):
            return NotImplemented

        a, b = self.real, self.imaginary
        c, d = other.real, other.imaginary

        denominator = c ** 2 + d ** 2
        if denominator == 0:
            raise ZeroDivisionError("cannot divide by zero")

        real = (a * c + b * d) / denominator
        imaginary = (b * c - a * d) / denominator
        return ComplexNumber(real, imaginary)

    def conjugate(self):
        """Return the complex conjugate of this number."""
        return ComplexNumber(self.real, -self.imaginary)

    def modulus(self):
        """Return the distance of the number from the origin."""
        return math.hypot(self.real, self.imaginary)

    def exp(self):
        """Return e raised to the power of this number."""
        magnitude = math.exp(self.real)
        return ComplexNumber(
            magnitude * math.cos(self.imaginary),
            magnitude * math.sin(self.imaginary),
        )