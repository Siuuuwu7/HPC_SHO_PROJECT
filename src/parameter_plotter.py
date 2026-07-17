# src/parameter_plotter.py

"""
Parameter Study Plotter

Generates publication-quality plots for

1. Mass Study
2. Spring Constant Study
3. Initial Displacement Study
"""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt


class ParameterPlotter:

    def __init__(self):

        self.output_directory = Path(

            "results/figures/parameter_study"

        )

        self.output_directory.mkdir(

            parents=True,

            exist_ok=True

        )

    # ======================================================
    # Helper
    # ======================================================

    def _finish(

        self,

        title,

        xlabel,

        ylabel,

        filename

    ):

        plt.title(

            title,

            fontsize=18,

            fontweight="bold"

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

        plt.tight_layout()

        plt.savefig(

            self.output_directory

            /

            filename,

            dpi=400,

            bbox_inches="tight"

        )

        plt.close()

    # ======================================================
    # Mass Study
    # ======================================================

    def mass_study(

        self,

        dataframe

    ):

        plt.figure(

            figsize=(10,6)

        )

        plt.plot(

            dataframe["Mass (kg)"],

            dataframe["Angular Frequency (rad/s)"],

            marker="o",

            markersize=7,

            linewidth=2

        )

        self._finish(

            "Angular Frequency vs Mass",

            "Mass (kg)",

            "Angular Frequency (rad/s)",

            "mass_vs_frequency.png"

        )

        plt.figure(

            figsize=(10,6)

        )

        plt.plot(

            dataframe["Mass (kg)"],

            dataframe["Period (s)"],

            marker="o",

            markersize=7,

            linewidth=2

        )

        self._finish(

            "Period vs Mass",

            "Mass (kg)",

            "Period (s)",

            "mass_vs_period.png"

        )

    # ======================================================
    # Spring Constant Study
    # ======================================================

    def spring_study(

        self,

        dataframe

    ):

        plt.figure(

            figsize=(10,6)

        )

        plt.plot(

            dataframe["Spring Constant (N/m)"],

            dataframe["Angular Frequency (rad/s)"],

            marker="o",

            markersize=7,

            linewidth=2

        )

        self._finish(

            "Angular Frequency vs Spring Constant",

            "Spring Constant (N/m)",

            "Angular Frequency (rad/s)",

            "spring_vs_frequency.png"

        )

        plt.figure(

            figsize=(10,6)

        )

        plt.plot(

            dataframe["Spring Constant (N/m)"],

            dataframe["Period (s)"],

            marker="o",

            markersize=7,

            linewidth=2

        )

        self._finish(

            "Period vs Spring Constant",

            "Spring Constant (N/m)",

            "Period (s)",

            "spring_vs_period.png"

        )

    # ======================================================
    # Initial Displacement Study
    # ======================================================

    def displacement_study(

        self,

        dataframe

    ):

        plt.figure(

            figsize=(10,6)

        )

        plt.plot(

            dataframe["Initial Position (m)"],

            dataframe["Amplitude (m)"],

            marker="o",

            markersize=7,

            linewidth=2

        )

        self._finish(

            "Amplitude vs Initial Displacement",

            "Initial Position (m)",

            "Amplitude (m)",

            "initial_displacement_vs_amplitude.png"

        )

    # ======================================================
    # Generate All
    # ======================================================

    def generate_all(

        self,

        mass_df,

        spring_df,

        displacement_df

    ):

        self.mass_study(

            mass_df

        )

        self.spring_study(

            spring_df

        )

        self.displacement_study(

            displacement_df

        )