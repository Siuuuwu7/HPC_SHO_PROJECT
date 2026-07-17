# src/convergence_plotter.py

"""
Convergence visualization module.

Creates:
- Error vs timestep plots
- Log-log convergence plots
"""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt



class ConvergencePlotter:


    def __init__(self):

        self.directory = Path(
            "results/figures/convergence"
        )

        self.directory.mkdir(
            parents=True,
            exist_ok=True
        )



    # --------------------------------------------------
    # Plot
    # --------------------------------------------------

    def plot(

        self,

        dataframe,

        solver_name,

        order

    ):


        plt.figure(

            figsize=(10,6)

        )


        plt.loglog(

            dataframe["dt"],

            dataframe["max_error"],

            marker="o",

            markersize=10,

            linewidth=2,

            label=solver_name

        )


        plt.xlabel(

            "Time Step Δt"

        )


        plt.ylabel(

            "Maximum Position Error"

        )


        plt.title(

            f"{solver_name} Convergence Study\n"
            f"Measured Order = {order:.2f}"

        )


        plt.grid(

            True,

            which="both"

        )


        plt.legend()



        plt.tight_layout()



        plt.savefig(

            self.directory

            /

            f"{solver_name.lower()}_convergence.png",

            dpi=400,

            bbox_inches="tight"

        )


        plt.close()