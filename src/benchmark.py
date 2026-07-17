# src/benchmark.py

"""
Advanced Benchmark Module

Measures:
    - Runtime
    - RAM Usage
    - Peak Memory
    - Speedup
    - Efficiency
"""

from __future__ import annotations

import os
import time
import tracemalloc
from dataclasses import dataclass

import pandas as pd
import psutil


# ==========================================================
# Benchmark Result
# ==========================================================

@dataclass
class BenchmarkResult:

    solver: str

    runtime: float

    ram_usage_mb: float

    peak_memory_mb: float


# ==========================================================
# Benchmark
# ==========================================================

class Benchmark:

    def __init__(self):

        self.results = []

    # ------------------------------------------------------

    @staticmethod
    def current_ram():

        process = psutil.Process(

            os.getpid()

        )

        return (

            process.memory_info().rss

            / 1024 ** 2

        )

    # ------------------------------------------------------

    def run(

        self,

        solver

    ):

        tracemalloc.start()

        ram_before = self.current_ram()

        start = time.perf_counter()

        solver.solve()

        end = time.perf_counter()

        ram_after = self.current_ram()

        current, peak = tracemalloc.get_traced_memory()

        tracemalloc.stop()

        self.results.append(

            BenchmarkResult(

                solver=

                solver.__class__.__name__

                .replace(

                    "Solver",

                    ""

                ),

                runtime=

                end - start,

                ram_usage_mb=

                ram_after - ram_before,

                peak_memory_mb=

                peak / 1024 ** 2

            )

        )

    # ------------------------------------------------------

    def dataframe(self):

        df = pd.DataFrame({

            "Solver":

            [

                r.solver

                for r in self.results

            ],

            "Runtime (s)":

            [

                r.runtime

                for r in self.results

            ],

            "RAM Usage (MB)":

            [

                r.ram_usage_mb

                for r in self.results

            ],

            "Peak Memory (MB)":

            [

                r.peak_memory_mb

                for r in self.results

            ]

        })

        baseline = df.iloc[0][

            "Runtime (s)"

        ]

        df["Speedup"] = (

            baseline

            /

            df["Runtime (s)"]

        )

        df["Efficiency (%)"] = (

            df["Speedup"]

            /

            len(df)

            *

            100

        )

        return df

    # ------------------------------------------------------

    def export(

        self,

        filename=

        "results/benchmarks/benchmark.csv"

    ):

        df = self.dataframe()

        df.to_csv(

            filename,

            index=False

        )

        return df

    # ------------------------------------------------------

    def print_summary(self):

        df = self.dataframe()

        print()

        print("=" * 75)

        print("BENCHMARK RESULTS")

        print("=" * 75)

        print(df)

        print("=" * 75)