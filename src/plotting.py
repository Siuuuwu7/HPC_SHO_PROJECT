"""
Professional plotting utilities for the SHO Project.

Every solver (Analytical, Euler, RK2, RK4, RK45)
will use these same plotting functions.
"""

from pathlib import Path

import matplotlib.pyplot as plt


plt.style.use("default")


FIGURE_PATH = Path("results/figures")


# --------------------------------------------------
# Figure Saving
# --------------------------------------------------

def save_figure(folder: str, filename: str):

    path = FIGURE_PATH / folder

    path.mkdir(parents=True, exist_ok=True)

    plt.tight_layout()

    plt.savefig(

        path / filename,

        dpi=400,

        bbox_inches="tight"

    )

    plt.close()


# --------------------------------------------------
# Generic Time Series Plot
# --------------------------------------------------

def plot_time_series(

    solutions,

    variable,

    ylabel,

    title,

    filename,

    folder="comparison"

):

    plt.figure(figsize=(12, 6))

    for name, solution in solutions.items():

        y = getattr(solution, variable)

        plt.plot(

            solution.time,

            y,

            linewidth=2,

            marker="o",

            markersize=5,

            markevery=5,

            label=name

        )

    plt.title(title, fontsize=16)

    plt.xlabel("Time (s)", fontsize=13)

    plt.ylabel(ylabel, fontsize=13)

    plt.grid(True)

    plt.minorticks_on()

    plt.grid(

        which="minor",

        linestyle=":",

        alpha=0.4

    )

    plt.legend()

    save_figure(folder, filename)


# --------------------------------------------------
# Phase Space
# --------------------------------------------------

def plot_phase_space(

    solutions,

    folder="phase_space"

):

    plt.figure(figsize=(8, 8))

    for name, solution in solutions.items():

        plt.plot(

            solution.position,

            solution.velocity,

            linewidth=2,

            marker="o",

            markersize=5,

            markevery=5,

            label=name

        )

    plt.title(

        "Phase Space",

        fontsize=16

    )

    plt.xlabel(

        "Position (m)",

        fontsize=13

    )

    plt.ylabel(

        "Velocity (m/s)",

        fontsize=13

    )

    plt.grid(True)

    plt.minorticks_on()

    plt.grid(

        which="minor",

        linestyle=":",

        alpha=0.4

    )

    plt.legend()

    save_figure(

        folder,

        "phase_space.png"

    )


# --------------------------------------------------
# Energy
# --------------------------------------------------

def plot_energy(

    solution,

    folder="energy"

):

    plt.figure(figsize=(12, 6))

    plt.plot(

        solution.time,

        solution.kinetic_energy,

        marker="o",

        markersize=5,

        markevery=5,

        linewidth=2,

        label="Kinetic"

    )

    plt.plot(

        solution.time,

        solution.potential_energy,

        marker="o",

        markersize=5,

        markevery=5,

        linewidth=2,

        label="Potential"

    )

    plt.plot(

        solution.time,

        solution.total_energy,

        marker="o",

        markersize=5,

        markevery=5,

        linewidth=2,

        linestyle="--",

        label="Total"

    )

    plt.title(

        "Energy vs Time",

        fontsize=16

    )

    plt.xlabel(

        "Time (s)",

        fontsize=13

    )

    plt.ylabel(

        "Energy (J)",

        fontsize=13

    )

    plt.grid(True)

    plt.minorticks_on()

    plt.grid(

        which="minor",

        linestyle=":",

        alpha=0.4

    )

    plt.legend()

    save_figure(

        folder,

        "energy.png"

    )


# --------------------------------------------------
# Plot Everything
# --------------------------------------------------

def generate_all_plots(

    solutions

):

    analytical = solutions["Analytical"]

    plot_time_series(

        solutions,

        variable="position",

        ylabel="Position (m)",

        title="Position vs Time",

        filename="position.png"

    )

    plot_time_series(

        solutions,

        variable="velocity",

        ylabel="Velocity (m/s)",

        title="Velocity vs Time",

        filename="velocity.png"

    )

    plot_time_series(

        solutions,

        variable="acceleration",

        ylabel="Acceleration (m/s²)",

        title="Acceleration vs Time",

        filename="acceleration.png"

    )

    plot_phase_space(

        solutions

    )

    plot_energy(

        analytical

    )