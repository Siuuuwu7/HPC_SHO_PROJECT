# src/benchmark_runner.py

"""
Benchmark Runner

Runs large benchmark simulations for all numerical solvers.
"""

from __future__ import annotations

from copy import deepcopy
from pathlib import Path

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

        Path(

            "results/benchmarks"

        ).mkdir(

            parents=True,

            exist_ok=True

        )

    # =====================================================
    # Prepare Large Benchmark
    # =====================================================

    def prepare(self):

        benchmark_config = deepcopy(

            self.config

        )

        # -------------------------------
        # Large enough for benchmarking
        # but still reasonable
        # -------------------------------

        benchmark_config.total_time = 100.0

        benchmark_config.dt = 0.001

        benchmark_config.steps = int(

            benchmark_config.total_time

            /

            benchmark_config.dt

        ) + 1

        return benchmark_config

    # =====================================================
    # Run
    # =====================================================

    def run(self):

        benchmark = Benchmark()

        benchmark_config = self.prepare()

        print()

        print("=" * 70)

        print("RUNNING PERFORMANCE BENCHMARK")

        print("=" * 70)

        print(

            f"Simulation Time : {benchmark_config.total_time}"

        )

        print(

            f"Time Step       : {benchmark_config.dt}"

        )

        print(

            f"Steps           : {benchmark_config.steps}"

        )

        print("=" * 70)

        print()

        for solver_class in self.solver_classes:

            solver = solver_class(

                self.oscillator,

                benchmark_config

            )

            print(

                f"Benchmarking {solver_class.__name__}..."

            )

            benchmark.run(

                solver

            )

        dataframe = benchmark.export(

            "results/benchmarks/benchmark.csv"

        )

        BenchmarkPlotter().generate_all(

            dataframe

        )

        benchmark.print_summary()

        print()

        print("=" * 70)

        print("BENCHMARK COMPLETED")

        print("=" * 70)

        print()

        return dataframe