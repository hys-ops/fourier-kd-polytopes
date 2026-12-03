"""Independent quadrature check for the two-field model in the paper (c = 1)."""
from math import hypot, sqrt

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.optimize import brentq


def check_angular_coefficients(optical_stiffness, beta, mixing, mass, time):
    nodes, weights = leggauss(32)
    # Split at the equator since one of the two measurements is a hemisphere.
    z = np.r_[(nodes - 1) / 2, (nodes + 1) / 2]
    weights = np.r_[weights, weights] / 4
    gamma = 1 / sqrt(1 - beta**2)
    kappa = mixing**2 / mass**2

    def primed_energy(radius, cosine):
        def dispersion_residual(energy):
            k2 = (gamma * (radius * cosine + beta * energy))**2
            k2 += radius**2 * (1 - cosine**2)
            gap = (mass**2 + (optical_stiffness - 1) * k2) / 2
            correction = mixing**2 * k2**2 / (hypot(gap, mixing * k2) + gap)
            return (energy - radius) * (energy + radius) + correction

        return brentq(dispersion_residual, 0.65 * radius, 1.1 * radius, xtol=5e-18)

    moment = (1 + beta * z)**4
    variance = weights @ (moment - weights @ moment)**2
    loss_coefficient = time**2 * kappa**2 * gamma**8 * variance / 4
    signed_coefficient = time * kappa * gamma**4 * (beta + beta**3 / 2) / 2
    for radius in (0.12, 0.06, 0.03, 0.015):
        energies = np.array([primed_energy(radius, angle) for angle in z])
        phases = time * (energies[None, :] - energies[:, None])
        pair_weights = weights[:, None] * weights[None, :]
        loss = np.sum(pair_weights * 2 * np.sin(phases / 2)**2)
        imaginary = np.sum(pair_weights[z > 0] * np.sin(phases[z > 0]))
        loss_ratio = loss / (loss_coefficient * radius**6)
        signed_ratio = imaginary / (signed_coefficient * radius**3)
        print(f"a={optical_stiffness:g}  r={radius:.3f}  "
              f"loss/prediction={loss_ratio:.7f}  ImKD/prediction={signed_ratio:.7f}")
    assert abs(loss_ratio - 1) < 0.0015 and abs(signed_ratio - 1) < 0.0015


if __name__ == "__main__":
    for stiffness in (0.65, 1, 1.8):
        check_angular_coefficients(stiffness, beta=0.3, mixing=0.5, mass=1, time=1)
