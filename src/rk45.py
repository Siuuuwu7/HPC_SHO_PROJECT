"""
Adaptive RK45 Solver

Uses SciPy's solve_ivp.
"""

import numpy as np

from scipy.integrate import solve_ivp

from src.base_solver import BaseSolver
from src.solution import SimulationResult


class RK45Solver(BaseSolver):

    def solve(self):

        t = self.config.time

        def system(_, y):

            x = y[0]

            v = y[1]

            dxdt = v

            dvdt = self.oscillator.acceleration(x)

            return [

                dxdt,

                dvdt

            ]

        solution = solve_ivp(

            system,

            (

                self.config.t_start,

                self.config.t_end

            ),

            [

                self.config.initial_position,

                self.config.initial_velocity

            ],

            method="RK45",

            t_eval=t

        )

        x = solution.y[0]

        v = solution.y[1]

        a = self.oscillator.acceleration(x)

        ke = self.oscillator.kinetic_energy(v)

        pe = self.oscillator.potential_energy(x)

        total = self.oscillator.total_energy(x, v)

        return SimulationResult(

            solver_name="RK45",

            time=t,

            position=x,

            velocity=v,

            acceleration=a,

            kinetic_energy=ke,

            potential_energy=pe,

            total_energy=total

        )