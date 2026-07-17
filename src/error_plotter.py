# src/error_plotter.py

"""
Error visualization module.

Generates:
- Absolute error plots
- Relative error plots
- Energy error plots
"""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt

from src.errors import ErrorAnalysis


class ErrorPlotter:

    def __init__(self):

        self.directory = Path(
            "results/figures/error"
        )

        self.directory.mkdir(
            parents=True,
            exist_ok=True
        )


    # --------------------------------------------------
    # Save helper
    # --------------------------------------------------

    def _save(
        self,
        filename
    ):

        plt.tight_layout()

        plt.savefig(
            self.directory / filename,
            dpi=400,
            bbox_inches="tight"
        )

        plt.close()


    # --------------------------------------------------
    # Absolute Error
    # --------------------------------------------------

    def plot_absolute_error(
        self,
        analysis: ErrorAnalysis
    ):

        plt.figure(
            figsize=(12,6)
        )

        plt.plot(
            analysis.numerical.time,
            analysis.position_error,
            marker="o",
            markersize=6,
            linewidth=2,
            label="Position Error"
        )


        plt.plot(
            analysis.numerical.time,
            analysis.velocity_error,
            marker="o",
            markersize=6,
            linewidth=2,
            label="Velocity Error"
        )


        plt.xlabel(
            "Time (s)"
        )

        plt.ylabel(
            "Absolute Error"
        )

        plt.title(
            f"Absolute Error - {analysis.numerical.solver_name}"
        )

        plt.grid(True)

        plt.legend()


        self._save(
            f"{analysis.numerical.solver_name.lower()}_absolute_error.png"
        )


    # --------------------------------------------------
    # Energy Error
    # --------------------------------------------------

    def plot_energy_error(
        self,
        analysis: ErrorAnalysis
    ):

        plt.figure(
            figsize=(12,6)
        )


        plt.plot(
            analysis.numerical.time,
            analysis.energy_error,
            marker="o",
            markersize=6,
            linewidth=2,
            label="Energy Error"
        )


        plt.xlabel(
            "Time (s)"
        )


        plt.ylabel(
            "Energy Error (J)"
        )


        plt.title(
            f"Energy Error - {analysis.numerical.solver_name}"
        )


        plt.grid(True)

        plt.legend()


        self._save(
            f"{analysis.numerical.solver_name.lower()}_energy_error.png"
        )


    # --------------------------------------------------
    # Relative Error
    # --------------------------------------------------

    def plot_relative_error(
        self,
        analysis: ErrorAnalysis
    ):

        plt.figure(
            figsize=(12,6)
        )


        plt.semilogy(

            analysis.numerical.time,

            analysis.relative_position_error,

            marker="o",

            markersize=6,

            linewidth=2,

            label="Relative Position Error"

        )


        plt.xlabel(
            "Time (s)"
        )


        plt.ylabel(
            "Relative Error"
        )


        plt.title(
            f"Relative Error - {analysis.numerical.solver_name}"
        )


        plt.grid(True)

        plt.legend()


        self._save(
            f"{analysis.numerical.solver_name.lower()}_relative_error.png"
        )


    # --------------------------------------------------
    # Generate All
    # --------------------------------------------------

    def generate_all(
        self,
        analysis: ErrorAnalysis
    ):

        self.plot_absolute_error(
            analysis
        )

        self.plot_energy_error(
            analysis
        )

        self.plot_relative_error(
            analysis
        )