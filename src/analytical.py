"""
Analytical Solver
"""

import numpy as np

from src.base_solver import BaseSolver
from src.solution import SimulationResult


class AnalyticalSolver(BaseSolver):

    def solve(self):

        t = self.config.time

        omega = self.oscillator.omega

        x0 = self.config.initial_position
        v0 = self.config.initial_velocity

        A = x0
        B = v0 / omega

        x = (

            A * np.cos(omega * t)

            +

            B * np.sin(omega * t)

        )

        v = (

            -A * omega * np.sin(omega * t)

            +

            B * omega * np.cos(omega * t)

        )

        a = self.oscillator.acceleration(x)

        ke = self.oscillator.kinetic_energy(v)

        pe = self.oscillator.potential_energy(x)

        total = self.oscillator.total_energy(x, v)

        return SimulationResult(

            solver_name="Analytical",

            time=t,

            position=x,

            velocity=v,

            acceleration=a,

            kinetic_energy=ke,

            potential_energy=pe,

            total_energy=total

        )