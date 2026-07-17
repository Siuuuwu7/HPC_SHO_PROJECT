"""
Result Exporter

Exports simulation data and summary statistics.
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd

from src.solution import SimulationResult


class ResultExporter:

    def __init__(self):

        self.output_directory = Path("results/data")

        self.output_directory.mkdir(

            parents=True,

            exist_ok=True

        )

    # =====================================================
    # Public
    # =====================================================

    def export(

        self,

        result: SimulationResult

    ) -> None:

        self.export_solution(result)

        self.export_summary_csv(result)

        self.export_summary_txt(result)

    # =====================================================
    # Full Simulation
    # =====================================================

    def export_solution(

        self,

        result: SimulationResult

    ) -> None:

        filename = (

            self.output_directory

            /

            f"{result.solver_name.lower()}.csv"

        )

        result.to_dataframe().to_csv(

            filename,

            index=False

        )

        print(

            f"✔ Saved: {filename}"

        )

    # =====================================================
    # Summary CSV
    # =====================================================

    def export_summary_csv(

        self,

        result: SimulationResult

    ) -> None:

        filename = (

            self.output_directory

            /

            f"{result.solver_name.lower()}_summary.csv"

        )

        result.summary_dataframe().to_csv(

            filename,

            index=False

        )

        print(

            f"✔ Saved: {filename}"

        )

    # =====================================================
    # Summary TXT
    # =====================================================

    def export_summary_txt(

        self,

        result: SimulationResult

    ) -> None:

        filename = (

            self.output_directory

            /

            f"{result.solver_name.lower()}_summary.txt"

        )

        with open(

            filename,

            "w",

            encoding="utf-8"

        ) as file:

            file.write("=" * 70 + "\n")

            file.write(

                f"{result.solver_name}\n"

            )

            file.write("=" * 70 + "\n\n")

            file.write(

                f"Amplitude            : {result.amplitude:.6f}\n"

            )

            file.write(

                f"Simulation Time      : {result.simulation_time:.6f}\n"

            )

            file.write(

                f"Time Step            : {result.dt:.6f}\n"

            )

            file.write(

                f"Number of Steps      : {result.number_of_steps}\n"

            )

            file.write(

                f"Maximum Energy       : {result.maximum_energy:.6f}\n"

            )

            file.write(

                f"Minimum Energy       : {result.minimum_energy:.6f}\n"

            )

            file.write(

                f"Average Energy       : {result.average_energy:.6f}\n"

            )

            file.write(

                f"Maximum Energy Error : {result.max_energy_error:.6e}\n"

            )

            file.write(

                f"Mean Energy Error    : {result.mean_energy_error:.6e}\n"

            )

            file.write(

                f"RMS Energy Error     : {result.rms_energy_error:.6e}\n"

            )

        print(

            f"✔ Saved: {filename}"

        )