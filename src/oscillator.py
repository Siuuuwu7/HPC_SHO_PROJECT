"""
Simple Harmonic Oscillator model.
"""

from __future__ import annotations

import numpy as np


class SimpleHarmonicOscillator:

    def __init__(
        self,
        mass: float,
        spring_constant: float
    ):

        self.mass = mass
        self.k = spring_constant

    # =====================================================
    # Angular Frequency
    # =====================================================

    @property
    def omega(self) -> float:
        """
        Angular frequency (rad/s)

        ω = √(k/m)
        """
        return np.sqrt(
            self.k /
            self.mass
        )

    @property
    def angular_frequency(self) -> float:
        """
        Alias for omega.
        """
        return self.omega

    # =====================================================
    # Frequency
    # =====================================================

    @property
    def frequency(self) -> float:
        """
        Frequency (Hz)

        f = ω / (2π)
        """
        return self.omega / (2 * np.pi)

    # =====================================================
    # Time Period
    # =====================================================

    @property
    def period(self) -> float:
        """
        Time period (s)

        T = 2π / ω
        """
        return (2 * np.pi) / self.omega

    # =====================================================
    # Acceleration
    # =====================================================

    def acceleration(
        self,
        position
    ):

        return -(self.k / self.mass) * position

    # =====================================================
    # Kinetic Energy
    # =====================================================

    def kinetic_energy(
        self,
        velocity
    ):

        return 0.5 * self.mass * velocity ** 2

    # =====================================================
    # Potential Energy
    # =====================================================

    def potential_energy(
        self,
        position
    ):

        return 0.5 * self.k * position ** 2

    # =====================================================
    # Total Energy
    # =====================================================

    def total_energy(
        self,
        position,
        velocity
    ):

        return (
            self.kinetic_energy(
                velocity
            )
            +
            self.potential_energy(
                position
            )
        )