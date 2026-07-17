# src/benchmark_runner.py

"""
Benchmark Runner

Runs large-scale benchmarks for all numerical solvers.

Uses a much larger simulation than the normal project
to obtain meaningful runtime and memory statistics.
"""

from __future__ import annotations

from copy import deepcopy

from src.benchmark import Benchmark
from src.benchmark_plotter import BenchmarkPlotter


class BenchmarkRunner:

    def __init__(

        self,

        oscillator,

        config,

        solver_classes

    ):

        self.oscillator = oscillator

        self.config = deepcopy(config)

        self.solver_classes = solver_classes

    # ==================================================
    # Large Benchmark Configuration
    # ==================================================

    def prepare(self):

        self.config.total_time = 10000.0

        self.config.dt = 0.001

        return self.config

    # ==================================================
    # Run
    # ==================================================

    def run(self):

        benchmark = Benchmark()

        config = self.prepare()

        print()

        print("=" * 75)

        print("RUNNING LARGE SCALE BENCHMARK")

        print("=" * 75)

        print(f"Simulation Time : {config.total_time}")

        print(f"Time Step       : {config.dt}")

        print(f"Estimated Steps : {int(config.total_time/config.dt)+1}")

        print("=" * 75)

        print()

        for solver_class in self.solver_classes:

            solver = solver_class(

                self.oscillator,

                config

            )

            print(

                f"Benchmarking {solver_class.__name__}..."

            )

            benchmark.run(

                solver

            )

        df = benchmark.export()

        benchmark.print_summary()

        BenchmarkPlotter().generate_all(df)

        print()

        print("=" * 75)

        print("Benchmark Finished")

        print("=" * 75)

        print()

        return df