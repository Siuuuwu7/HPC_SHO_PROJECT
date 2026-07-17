# src/parameter_study.py

"""
Parameter Study

Performs automated parameter sweeps for

1. Mass
2. Spring Constant
3. Initial Displacement
"""

from __future__ import annotations

from copy import deepcopy
from pathlib import Path

import numpy as np
import pandas as pd

from src.oscillator import SimpleHarmonicOscillator
from src.analytical import AnalyticalSolver


class ParameterStudy:

    def __init__(self, config):

        self.config = deepcopy(config)

        Path("results/data").mkdir(
            parents=True,
            exist_ok=True
        )

    # =====================================================
    # Mass Study
    # =====================================================

    def mass_study(self, masses):

        frequency = []
        period = []
        amplitude = []

        for m in masses:

            cfg = deepcopy(self.config)

            cfg.mass = m

            oscillator = SimpleHarmonicOscillator(
                mass=m,
                spring_constant=cfg.spring_constant
            )

            result = AnalyticalSolver(
                oscillator,
                cfg
            ).solve()

            frequency.append(
                oscillator.frequency
            )

            period.append(
                oscillator.period
            )

            amplitude.append(
                np.max(
                    np.abs(
                        result.position
                    )
                )
            )

        dataframe = pd.DataFrame({

            "Mass (kg)": masses,

            "Frequency (Hz)": frequency,

            "Angular Frequency (rad/s)":
            2 * np.pi * np.array(frequency),

            "Period (s)": period,

            "Amplitude (m)": amplitude

        })

        dataframe.to_csv(

            "results/data/mass_parameter_study.csv",

            index=False

        )

        return dataframe

    # =====================================================
    # Spring Constant Study
    # =====================================================

    def spring_constant_study(

        self,

        spring_constants

    ):

        frequency = []
        period = []
        amplitude = []

        for k in spring_constants:

            cfg = deepcopy(self.config)

            cfg.spring_constant = k

            oscillator = SimpleHarmonicOscillator(

                mass=cfg.mass,

                spring_constant=k

            )

            result = AnalyticalSolver(

                oscillator,

                cfg

            ).solve()

            frequency.append(

                oscillator.frequency

            )

            period.append(

                oscillator.period

            )

            amplitude.append(

                np.max(

                    np.abs(

                        result.position

                    )

                )

            )

        dataframe = pd.DataFrame({

            "Spring Constant (N/m)":

            spring_constants,

            "Frequency (Hz)":

            frequency,

            "Angular Frequency (rad/s)":

            2 * np.pi * np.array(frequency),

            "Period (s)":

            period,

            "Amplitude (m)":

            amplitude

        })

        dataframe.to_csv(

            "results/data/spring_parameter_study.csv",

            index=False

        )

        return dataframe

    # =====================================================
    # Initial Position Study
    # =====================================================

    def displacement_study(

        self,

        displacements

    ):

        amplitude = []
        frequency = []
        period = []

        for x0 in displacements:

            cfg = deepcopy(self.config)

            cfg.initial_position = x0

            oscillator = SimpleHarmonicOscillator(

                mass=cfg.mass,

                spring_constant=cfg.spring_constant

            )

            result = AnalyticalSolver(

                oscillator,

                cfg

            ).solve()

            amplitude.append(

                np.max(

                    np.abs(

                        result.position

                    )

                )

            )

            frequency.append(

                oscillator.frequency

            )

            period.append(

                oscillator.period

            )

        dataframe = pd.DataFrame({

            "Initial Position (m)":

            displacements,

            "Amplitude (m)":

            amplitude,

            "Frequency (Hz)":

            frequency,

            "Angular Frequency (rad/s)":

            2 * np.pi * np.array(frequency),

            "Period (s)":

            period

        })

        dataframe.to_csv(

            "results/data/displacement_parameter_study.csv",

            index=False

        )

        return dataframe