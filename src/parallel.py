"""
parallel.py

Parallel execution utilities for running multiple
independent simulations simultaneously.

Current backend:
    - concurrent.futures.ProcessPoolExecutor

Future extensions:
    - MPI
    - Dask
    - Ray
"""

from __future__ import annotations

from concurrent.futures import ProcessPoolExecutor
from concurrent.futures import as_completed


# ==========================================================
# Worker Function
# ==========================================================

def run_solver(solver):
    """
    Top-level worker function.

    A top-level function is required for
    Windows multiprocessing because lambdas
    and nested functions cannot be pickled.
    """

    return solver.solve()


# ==========================================================
# Parallel Runner
# ==========================================================

class ParallelRunner:

    def __init__(

        self,

        max_workers=None

    ):

        self.max_workers = max_workers

    # ------------------------------------------------------

    def run(

        self,

        solvers

    ):

        results = []

        with ProcessPoolExecutor(

            max_workers=self.max_workers

        ) as executor:

            futures = [

                executor.submit(

                    run_solver,

                    solver

                )

                for solver in solvers

            ]

            for future in as_completed(

                futures

            ):

                results.append(

                    future.result()

                )

        return results