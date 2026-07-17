"""
Simulation Manager

Stores every simulation result and provides
helper methods for retrieval and iteration.
"""

from __future__ import annotations

from src.solution import SimulationResult


class SimulationManager:

    def __init__(self):

        self._results: dict[str, SimulationResult] = {}

    # =====================================================
    # Add Result
    # =====================================================

    def add(
        self,
        result: SimulationResult
    ) -> None:

        self._results[result.solver_name] = result

    # =====================================================
    # Get One Solver
    # =====================================================

    def get(
        self,
        solver_name: str
    ) -> SimulationResult:

        return self._results[solver_name]

    # =====================================================
    # Check Existence
    # =====================================================

    def exists(
        self,
        solver_name: str
    ) -> bool:

        return solver_name in self._results

    # =====================================================
    # Remove Solver
    # =====================================================

    def remove(
        self,
        solver_name: str
    ) -> None:

        if solver_name in self._results:

            del self._results[solver_name]

    # =====================================================
    # Clear
    # =====================================================

    def clear(self) -> None:

        self._results.clear()

    # =====================================================
    # Solver Names
    # =====================================================

    def names(self) -> list[str]:

        return list(self._results.keys())

    # =====================================================
    # Results
    # =====================================================

    def results(self) -> list[SimulationResult]:

        return list(self._results.values())

    # =====================================================
    # Dictionary
    # =====================================================

    def as_dict(self) -> dict[str, SimulationResult]:

        return self._results

    # =====================================================
    # Number of Solvers
    # =====================================================

    def __len__(self) -> int:

        return len(self._results)

    # =====================================================
    # Iterator
    # =====================================================

    def __iter__(self):

        return iter(self._results.values())

    # =====================================================
    # Index Access
    # =====================================================

    def __getitem__(
        self,
        solver_name: str
    ) -> SimulationResult:

        return self._results[solver_name]

    # =====================================================
    # Contains
    # =====================================================

    def __contains__(
        self,
        solver_name: str
    ) -> bool:

        return solver_name in self._results

    # =====================================================
    # String Representation
    # =====================================================

    def __repr__(self) -> str:

        return (
            f"SimulationManager("
            f"{len(self)} solvers: "
            f"{', '.join(self.names())})"
        )