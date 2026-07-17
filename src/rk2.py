"""
RK2 (Midpoint Method) Solver

Second-order Runge-Kutta method for the
Simple Harmonic Oscillator.
"""

import numpy as np

from src.base_solver import BaseSolver
from src.solution import SimulationResult


class RK2Solver(BaseSolver):
    """
    Second-order Runge-Kutta (Midpoint) solver.
    """

    def solve(self) -> SimulationResult:

        t = self.config.time
        n = len(t)
        dt = self.config.dt

        # -------------------------------------------------
        # Allocate Arrays
        # -------------------------------------------------

        x = np.zeros(n)
        v = np.zeros(n)

        a = np.zeros(n)

        ke = np.zeros(n)
        pe = np.zeros(n)
        total = np.zeros(n)

        # -------------------------------------------------
        # Initial Conditions
        # -------------------------------------------------

        x[0] = self.config.initial_position
        v[0] = self.config.initial_velocity

        # -------------------------------------------------
        # RK2 Integration
        # -------------------------------------------------

        for i in range(n - 1):

            # Current slope
            k1x = v[i]
            k1v = self.oscillator.acceleration(x[i])

            # Midpoint estimate
            x_mid = x[i] + 0.5 * dt * k1x
            v_mid = v[i] + 0.5 * dt * k1v

            # Midpoint slope
            k2x = v_mid
            k2v = self.oscillator.acceleration(x_mid)

            # Update
            x[i + 1] = x[i] + dt * k2x
            v[i + 1] = v[i] + dt * k2v

        # -------------------------------------------------
        # Derived Quantities
        # -------------------------------------------------

        a = self.oscillator.acceleration(x)

        ke = self.oscillator.kinetic_energy(v)

        pe = self.oscillator.potential_energy(x)

        total = self.oscillator.total_energy(x, v)

        # -------------------------------------------------
        # Return
        # -------------------------------------------------

        return SimulationResult(

            solver_name="RK2",

            time=t,

            position=x,

            velocity=v,

            acceleration=a,

            kinetic_energy=ke,

            potential_energy=pe,

            total_energy=total

        )