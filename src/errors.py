# src/errors.py

"""
Error analysis module.

Compares numerical solutions against analytical solutions.
"""

from __future__ import annotations

import numpy as np

from src.solution import SimulationResult


class ErrorAnalysis:

    def __init__(
        self,
        exact: SimulationResult,
        numerical: SimulationResult
    ):

        self.exact = exact
        self.numerical = numerical


    # --------------------------------------------------
    # Absolute Errors
    # --------------------------------------------------

    @property
    def position_error(self):

        return np.abs(
            self.exact.position -
            self.numerical.position
        )


    @property
    def velocity_error(self):

        return np.abs(
            self.exact.velocity -
            self.numerical.velocity
        )


    @property
    def acceleration_error(self):

        return np.abs(
            self.exact.acceleration -
            self.numerical.acceleration
        )


    @property
    def energy_error(self):

        return np.abs(
            self.exact.total_energy -
            self.numerical.total_energy
        )


    # --------------------------------------------------
    # Relative Errors
    # --------------------------------------------------

    @property
    def relative_position_error(self):

        denominator = np.maximum(
            np.abs(self.exact.position),
            1e-14
        )

        return self.position_error / denominator


    @property
    def relative_velocity_error(self):

        denominator = np.maximum(
            np.abs(self.exact.velocity),
            1e-14
        )

        return self.velocity_error / denominator


    @property
    def relative_energy_error(self):

        denominator = np.maximum(
            np.abs(self.exact.total_energy),
            1e-14
        )

        return self.energy_error / denominator


    # --------------------------------------------------
    # Error Statistics
    # --------------------------------------------------

    def maximum_error(
        self,
        error_array
    ):

        return float(
            np.max(error_array)
        )


    def mean_error(
        self,
        error_array
    ):

        return float(
            np.mean(error_array)
        )


    def rms_error(
        self,
        error_array
    ):

        return float(
            np.sqrt(
                np.mean(
                    error_array ** 2
                )
            )
        )


    # --------------------------------------------------
    # Summary
    # --------------------------------------------------

    def summary(self):

        print()

        print("=" * 70)

        print(
            f"Error Analysis : {self.numerical.solver_name}"
        )

        print("=" * 70)

        print(
            f"Maximum Position Error : "
            f"{self.maximum_error(self.position_error):.6e}"
        )

        print(
            f"RMS Position Error     : "
            f"{self.rms_error(self.position_error):.6e}"
        )

        print(
            f"Maximum Velocity Error : "
            f"{self.maximum_error(self.velocity_error):.6e}"
        )

        print(
            f"RMS Velocity Error     : "
            f"{self.rms_error(self.velocity_error):.6e}"
        )

        print(
            f"Maximum Energy Error   : "
            f"{self.maximum_error(self.energy_error):.6e}"
        )

        print(
            f"RMS Energy Error       : "
            f"{self.rms_error(self.energy_error):.6e}"
        )

        print("=" * 70)