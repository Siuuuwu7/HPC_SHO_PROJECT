"""
Euler Method Solver

First-order explicit numerical solver for the
Simple Harmonic Oscillator.
"""

import numpy as np

from src.base_solver import BaseSolver
from src.solution import SimulationResult


class EulerSolver(BaseSolver):
    """
    Explicit Euler Method

    dx/dt = v
    dv/dt = a(x)
    """

    def solve(self) -> SimulationResult:

        t = self.config.time

        n = len(t)

        # ---------------------------------------------
        # Allocate memory
        # ---------------------------------------------

        x = np.zeros(n)

        v = np.zeros(n)

        a = np.zeros(n)

        ke = np.zeros(n)

        pe = np.zeros(n)

        total = np.zeros(n)

        # ---------------------------------------------
        # Initial Conditions
        # ---------------------------------------------

        x[0] = self.config.initial_position

        v[0] = self.config.initial_velocity

        dt = self.config.dt

        # ---------------------------------------------
        # Euler Integration
        # ---------------------------------------------

        for i in range(n - 1):

            a[i] = self.oscillator.acceleration(x[i])

            x[i + 1] = x[i] + dt * v[i]

            v[i + 1] = v[i] + dt * a[i]

        # Last acceleration
        a[-1] = self.oscillator.acceleration(x[-1])

        # ---------------------------------------------
        # Energies
        # ---------------------------------------------

        ke = self.oscillator.kinetic_energy(v)

        pe = self.oscillator.potential_energy(x)

        total = self.oscillator.total_energy(x, v)

        # ---------------------------------------------
        # Return
        # ---------------------------------------------

        return SimulationResult(

            solver_name="Euler",

            time=t,

            position=x,

            velocity=v,

            acceleration=a,

            kinetic_energy=ke,

            potential_energy=pe,

            total_energy=total

        )