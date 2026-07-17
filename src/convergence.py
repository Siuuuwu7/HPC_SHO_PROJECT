# src/convergence.py

"""
Convergence Study Module

Tests numerical order of accuracy by
running simulations with different time steps.
"""

from __future__ import annotations

import numpy as np

import pandas as pd

from src.errors import ErrorAnalysis



class ConvergenceStudy:


    def __init__(
        self,
        analytical_solver,
        numerical_solver_class,
        config
    ):

        self.analytical_solver = analytical_solver

        self.numerical_solver_class = numerical_solver_class

        self.config = config


        self.results = []



    # --------------------------------------------------
    # Run Study
    # --------------------------------------------------

    def run(
        self,
        dt_values
    ):


        for dt in dt_values:


            self.config.dt = dt


            exact = (

                self.analytical_solver(
                    self.analytical_solver.oscillator,
                    self.config
                )

                .solve()

            )


            numerical = (

                self.numerical_solver_class(

                    self.analytical_solver.oscillator,

                    self.config

                )

                .solve()

            )


            error = ErrorAnalysis(

                exact,

                numerical

            )


            self.results.append({

                "dt": dt,

                "max_error":
                    error.maximum_error(
                        error.position_error
                    )

            })


        return self.results



    # --------------------------------------------------
    # Dataframe
    # --------------------------------------------------

    def dataframe(self):

        return pd.DataFrame(

            self.results

        )



    # --------------------------------------------------
    # Estimate Order
    # --------------------------------------------------

    def convergence_order(self):


        data = self.dataframe()


        dt = data["dt"].values

        error = data["max_error"].values



        slope, _ = np.polyfit(

            np.log(dt),

            np.log(error),

            1

        )


        return slope