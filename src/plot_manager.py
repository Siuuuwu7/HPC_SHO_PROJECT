"""
Plot Manager

Generates all publication-quality plots.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt

from src.manager import SimulationManager


class PlotManager:

    COLORS = {
        "Analytical": "black",
        "Euler": "red",
        "RK2": "royalblue",
        "RK4": "green",
        "RK45": "purple"
    }

    def __init__(self, manager: SimulationManager):

        self.manager = manager

        self.root = Path("results/figures")

        self.root.mkdir(
            parents=True,
            exist_ok=True
        )

        for folder in [
            "comparison",
            "phase_space",
            "energy",
            "error"
        ]:

            (
                self.root / folder

            ).mkdir(

                parents=True,

                exist_ok=True

            )

    # =====================================================
    # Internal
    # =====================================================

    def _finish_plot(

        self,

        title,

        xlabel,

        ylabel,

        filename

    ):

        plt.title(

            title,

            fontsize=18,

            weight="bold"

        )

        plt.xlabel(

            xlabel,

            fontsize=13

        )

        plt.ylabel(

            ylabel,

            fontsize=13

        )

        plt.grid(

            True,

            alpha=0.35

        )

        plt.minorticks_on()

        plt.legend()

        plt.tight_layout()

        plt.savefig(

            filename,

            dpi=400,

            bbox_inches="tight"

        )

        plt.close()

    # =====================================================
    # Position
    # =====================================================

    def plot_position(self):

        plt.figure(figsize=(12, 6))

        for result in self.manager:

            plt.plot(
                result.time,
                result.position,
                linewidth=2,
                marker="o",
                markersize=7,
                markerfacecolor="white",
                markeredgewidth=1.8,
                label=result.solver_name,
                color=self.COLORS.get(result.solver_name)
            )

        self._finish_plot(
            "Position vs Time",
            "Time (s)",
            "Position (m)",
            self.root / "comparison" / "position.png"
        )

    # =====================================================
    # Velocity
    # =====================================================

    def plot_velocity(self):

        plt.figure(figsize=(12, 6))

        for result in self.manager:

            plt.plot(
                result.time,
                result.velocity,
                linewidth=2,
                marker="o",
                markersize=7,
                markerfacecolor="white",
                markeredgewidth=1.8,
                label=result.solver_name,
                color=self.COLORS.get(result.solver_name)
            )

        self._finish_plot(
            "Velocity vs Time",
            "Time (s)",
            "Velocity (m/s)",
            self.root / "comparison" / "velocity.png"
        )

    # =====================================================
    # Acceleration
    # =====================================================

    def plot_acceleration(self):

        plt.figure(figsize=(12, 6))

        for result in self.manager:

            plt.plot(
                result.time,
                result.acceleration,
                linewidth=2,
                marker="o",
                markersize=7,
                markerfacecolor="white",
                markeredgewidth=1.8,
                label=result.solver_name,
                color=self.COLORS.get(result.solver_name)
            )

        self._finish_plot(
            "Acceleration vs Time",
            "Time (s)",
            "Acceleration (m/s²)",
            self.root / "comparison" / "acceleration.png"
        )

    # =====================================================
    # Energy (All Solvers)
    # =====================================================

    def plot_energy(self):

        plt.figure(figsize=(12, 6))

        for result in self.manager:

            plt.plot(
                result.time,
                result.total_energy,
                linewidth=2,
                marker="o",
                markersize=7,
                markerfacecolor="white",
                markeredgewidth=1.8,
                label=result.solver_name,
                color=self.COLORS.get(result.solver_name)
            )

        self._finish_plot(
            "Total Energy (All Solvers)",
            "Time (s)",
            "Energy (J)",
            self.root / "energy" / "total_energy.png"
        )

    # =====================================================
    # Energy (Without Euler)
    # =====================================================

    def plot_energy_without_euler(self):

        plt.figure(figsize=(12, 6))

        for result in self.manager:

            if result.solver_name == "Euler":
                continue

            plt.plot(
                result.time,
                result.total_energy,
                linewidth=2,
                marker="o",
                markersize=7,
                markerfacecolor="white",
                markeredgewidth=1.8,
                label=result.solver_name,
                color=self.COLORS.get(result.solver_name)
            )

        self._finish_plot(
            "Total Energy (Without Euler)",
            "Time (s)",
            "Energy (J)",
            self.root / "energy" / "total_energy_without_euler.png"
        )

    # =====================================================
    # Phase Space
    # =====================================================

    def plot_phase_space(self):

        plt.figure(figsize=(8, 8))

        for result in self.manager:

            plt.plot(
                result.position,
                result.velocity,
                linewidth=2,
                marker="o",
                markersize=7,
                markerfacecolor="white",
                markeredgewidth=1.8,
                label=result.solver_name,
                color=self.COLORS.get(result.solver_name)
            )

        self._finish_plot(
            "Phase Space",
            "Position (m)",
            "Velocity (m/s)",
            self.root / "phase_space" / "phase_space.png"
        )

    # =====================================================
    # Generate Everything
    # =====================================================

    def generate_all(self):

        self.plot_position()

        self.plot_velocity()

        self.plot_acceleration()

        self.plot_energy()

        self.plot_energy_without_euler()

        self.plot_phase_space()