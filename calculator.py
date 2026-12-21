import numpy as np
from scipy.special import spherical_jn, spherical_yn

class RCSCalculator:

    def __init__(self, diameter):
        self.radius = diameter / 2

    def calculate_one(self, frequency):
        c = 3 * 1e8
        wavelength = c / frequency
        x = 2 * np.pi / wavelength * self.radius  

        n_max = int(np.ceil(x + 4 * x ** (1 / 3) + 2))
        n = np.arange(1, n_max + 1)

        jn = spherical_jn(n, x)
        jn_prev = spherical_jn(n - 1, x)
        hn = jn + 1j * spherical_yn(n, x)
        hn_prev = jn_prev + 1j * spherical_yn(n - 1, x)

        a_n = jn / hn
        b_n = (x * jn_prev - n * jn) / (x * hn_prev - n * hn)

        total = np.sum((-1.0) ** n * (n + 0.5) * (b_n - a_n))
        return wavelength ** 2 / np.pi * np.abs(total) ** 2

    def calculate(self, fmin, fmax, points=1000):
        frequencies = np.linspace(fmin, fmax, points)
        rcs = np.array([self.calculate_one(f) for f in frequencies])
        return frequencies, rcs