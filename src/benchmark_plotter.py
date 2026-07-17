# src/benchmark_plotter.py

"""
Benchmark Visualization

Generates:
    - Runtime Comparison
    - RAM Usage Comparison
    - Peak Memory Comparison
    - Speedup Comparison
"""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt


class BenchmarkPlotter:

    def __init__(self):

        self.output_dir = Path(

            "results/benchmarks"

        )

        self.output_dir.mkdir(

            parents=True,

            exist_ok=True

        )

    # --------------------------------------------------

    def runtime_plot(

        self,

        df

    ):

        plt.figure(

            figsize=(10, 6)

        )

        plt.bar(

            df["Solver"],

            df["Runtime (s)"]

        )

        plt.title(

            "Runtime Comparison"

        )

        plt.xlabel(

            "Solver"

        )

        plt.ylabel(

            "Runtime (s)"

        )

        plt.grid(

            alpha=0.3

        )

        plt.tight_layout()

        plt.savefig(

            self.output_dir

            /

            "runtime_comparison.png",

            dpi=400,

            bbox_inches="tight"

        )

        plt.close()

    # --------------------------------------------------

    def ram_plot(

        self,

        df

    ):

        plt.figure(

            figsize=(10, 6)

        )

        plt.bar(

            df["Solver"],

            df["RAM Usage (MB)"]

        )

        plt.title(

            "RAM Usage Comparison"

        )

        plt.xlabel(

            "Solver"

        )

        plt.ylabel(

            "RAM (MB)"

        )

        plt.grid(

            alpha=0.3

        )

        plt.tight_layout()

        plt.savefig(

            self.output_dir

            /

            "ram_usage_comparison.png",

            dpi=400,

            bbox_inches="tight"

        )

        plt.close()

    # --------------------------------------------------

    def peak_memory_plot(

        self,

        df

    ):

        plt.figure(

            figsize=(10, 6)

        )

        plt.bar(

            df["Solver"],

            df["Peak Memory (MB)"]

        )

        plt.title(

            "Peak Memory Comparison"

        )

        plt.xlabel(

            "Solver"

        )

        plt.ylabel(

            "Peak Memory (MB)"

        )

        plt.grid(

            alpha=0.3

        )

        plt.tight_layout()

        plt.savefig(

            self.output_dir

            /

            "peak_memory_comparison.png",

            dpi=400,

            bbox_inches="tight"

        )

        plt.close()

    # --------------------------------------------------

    def speedup_plot(

        self,

        df

    ):

        plt.figure(

            figsize=(10, 6)

        )

        plt.bar(

            df["Solver"],

            df["Speedup"]

        )

        plt.title(

            "Speedup Comparison"

        )

        plt.xlabel(

            "Solver"

        )

        plt.ylabel(

            "Speedup"

        )

        plt.grid(

            alpha=0.3

        )

        plt.tight_layout()

        plt.savefig(

            self.output_dir

            /

            "speedup_comparison.png",

            dpi=400,

            bbox_inches="tight"

        )

        plt.close()

    # --------------------------------------------------

    def generate_all(

        self,

        df

    ):

        self.runtime_plot(df)

        self.ram_plot(df)

        self.peak_memory_plot(df)

        self.speedup_plot(df)