"""
Base solver class.

Every numerical solver in this project will inherit from this class.
"""

from abc import ABC, abstractmethod

from src.config import SimulationConfig
from src.oscillator import SimpleHarmonicOscillator
from src.solution import SimulationResult


class BaseSolver(ABC):
    """
    Abstract base class for all solvers.
    """

    def __init__(
        self,
        oscillator: SimpleHarmonicOscillator,
        config: SimulationConfig
    ):

        self.oscillator = oscillator
        self.config = config

    @abstractmethod
    def solve(self) -> SimulationResult:
        """
        Compute the solution.
        """
        pass