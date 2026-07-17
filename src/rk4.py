"""
Fourth Order Runge-Kutta Solver
"""

import numpy as np

from src.base_solver import BaseSolver
from src.solution import SimulationResult


class RK4Solver(BaseSolver):

    def solve(self) -> SimulationResult:

        t = self.config.time
        n = len(t)
        dt = self.config.dt

        x = np.zeros(n)
        v = np.zeros(n)

        x[0] = self.config.initial_position
        v[0] = self.config.initial_velocity

        for i in range(n - 1):

            # ----------------------------
            # k1
            # ----------------------------

            k1x = v[i]
            k1v = self.oscillator.acceleration(x[i])

            # ----------------------------
            # k2
            # ----------------------------

            k2x = v[i] + 0.5 * dt * k1v

            k2v = self.oscillator.acceleration(

                x[i] + 0.5 * dt * k1x

            )

            # ----------------------------
            # k3
            # ----------------------------

            k3x = v[i] + 0.5 * dt * k2v

            k3v = self.oscillator.acceleration(

                x[i] + 0.5 * dt * k2x

            )

            # ----------------------------
            # k4
            # ----------------------------

            k4x = v[i] + dt * k3v

            k4v = self.oscillator.acceleration(

                x[i] + dt * k3x

            )

            # ----------------------------
            # Update
            # ----------------------------

            x[i + 1] = x[i] + dt / 6 * (

                k1x

                + 2 * k2x

                + 2 * k3x

                + k4x

            )

            v[i + 1] = v[i] + dt / 6 * (

                k1v

                + 2 * k2v

                + 2 * k3v

                + k4v

            )

        acceleration = self.oscillator.acceleration(x)

        kinetic = self.oscillator.kinetic_energy(v)

        potential = self.oscillator.potential_energy(x)

        total = self.oscillator.total_energy(x, v)

        return SimulationResult(

            solver_name="RK4",

            time=t,

            position=x,

            velocity=v,

            acceleration=acceleration,

            kinetic_energy=kinetic,

            potential_energy=potential,

            total_energy=total

        )