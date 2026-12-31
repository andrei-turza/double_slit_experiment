"""Own complex number type."""
import math


class Complex:
    """A complex number re + i*im."""

    def __init__(self, re=0.0, im=0.0):
        """Store the real and imaginary parts."""
        self.re, self.im = re, im

    def __add__(self, other):
        """Return self + other."""
        return Complex(self.re + other.re, self.im + other.im)

    def __mul__(self, other):
        """Return self * other."""
        return Complex(self.re * other.re - self.im * other.im,
                       self.re * other.im + self.im * other.re)

    def abs2(self):
        """Return the squared modulus."""
        return self.re ** 2 + self.im ** 2

    @staticmethod
    def phasor(phase):
        """Return exp(i*phase) using Euler's formula."""
        return Complex(math.cos(phase), math.sin(phase))
