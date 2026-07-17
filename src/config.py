"""
Project configuration.
"""

from dataclasses import dataclass
import numpy as np


@dataclass(slots=True)
class SimulationConfig:
    """
    Configuration for the Simple Harmonic Oscillator simulation.
    """

    # -----------------------------
    # Physical Parameters
    # -----------------------------
    mass: float = 1.0
    spring_constant: float = 1.0

    # -----------------------------
    # Initial Conditions
    # -----------------------------
    initial_position: float = 1.0
    initial_velocity: float = 0.0

    # -----------------------------
    # Time
    # -----------------------------
    t_start: float = 0.0
    t_end: float = 20.0
    dt: float = 0.5

    @property
    def omega(self) -> float:
        return np.sqrt(self.spring_constant / self.mass)

    @property
    def time(self) -> np.ndarray:
        return np.arange(
            self.t_start,
            self.t_end + self.dt,
            self.dt
        )