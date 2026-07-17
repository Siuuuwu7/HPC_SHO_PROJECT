"""
Main Program

Simple Harmonic Oscillator Simulation
"""

from src.config import SimulationConfig
from src.oscillator import SimpleHarmonicOscillator

from src.manager import SimulationManager
from src.result_exporter import ResultExporter
from src.plot_manager import PlotManager

from src.errors import ErrorAnalysis
from src.error_plotter import ErrorPlotter

from src.analytical import AnalyticalSolver
from src.euler import EulerSolver
from src.rk2 import RK2Solver
from src.rk4 import RK4Solver
from src.rk45 import RK45Solver

from src.benchmark_runner import BenchmarkRunner
from src.parameter_study import ParameterStudy
from src.parameter_plotter import ParameterPlotter


def main():

    print()
    print("=" * 70)
    print(" SIMPLE HARMONIC OSCILLATOR SIMULATION ")
    print("=" * 70)

    # =====================================================
    # Configuration
    # =====================================================

    config = SimulationConfig()

    oscillator = SimpleHarmonicOscillator(
        mass=config.mass,
        spring_constant=config.spring_constant
    )

    manager = SimulationManager()

    exporter = ResultExporter()

    error_plotter = ErrorPlotter()

    # =====================================================
    # Solvers
    # =====================================================

    solvers = [

        AnalyticalSolver(
            oscillator,
            config
        ),

        EulerSolver(
            oscillator,
            config
        ),

        RK2Solver(
            oscillator,
            config
        ),

        RK4Solver(
            oscillator,
            config
        ),

        RK45Solver(
            oscillator,
            config
        )

    ]

    # =====================================================
    # Run Solvers
    # =====================================================

    print("\nRunning Numerical Solvers...\n")

    for solver in solvers:

        print(f"Running {solver.__class__.__name__}...")

        result = solver.solve()

        manager.add(result)

        exporter.export(result)

        result.summary()

    print("\nAll Solvers Finished.\n")

    # =====================================================
    # Generate Plots
    # =====================================================

    print("Generating Comparison Plots...")

    PlotManager(manager).generate_all()

    print("Plots Generated.\n")

    # =====================================================
    # Error Analysis
    # =====================================================

    print("Running Error Analysis...\n")

    analytical = manager.get("Analytical")

    for name in manager.names():

        if name == "Analytical":
            continue

        numerical = manager.get(name)

        analysis = ErrorAnalysis(
            analytical,
            numerical
        )

        analysis.summary()

        error_plotter.generate_all(
            analysis
        )

    print("Error Analysis Complete.\n")

    # =====================================================
    # Benchmark
    # =====================================================

    print("=" * 70)
    print("RUNNING PERFORMANCE BENCHMARK")
    print("=" * 70)

    try:

        BenchmarkRunner(

            oscillator,

            config,

            [

                AnalyticalSolver,

                EulerSolver,

                RK2Solver,

                RK4Solver,

                RK45Solver

            ]

        ).run()

        print("\nBenchmark Completed Successfully.\n")

    except Exception as e:

        print("\nBenchmark Failed!\n")

        print(e)

    # =====================================================
    # Parameter Study
    # =====================================================

    print("=" * 70)
    print("RUNNING PARAMETER STUDY")
    print("=" * 70)

    try:

        parameter = ParameterStudy(config)

        print("Mass Study...")

        mass_df = parameter.mass_study(

            masses=[

                0.1,
                0.5,
                1,
                2,
                3,
                4,
                5,
                7,
                10

            ]

        )

        print("Spring Constant Study...")

        spring_df = parameter.spring_constant_study(

            spring_constants=[

                1,
                5,
                10,
                20,
                30,
                40,
                50,
                75,
                100

            ]

        )

        print("Initial Displacement Study...")

        displacement_df = parameter.displacement_study(

            displacements=[

                0.1,
                0.25,
                0.5,
                1,
                2,
                3,
                5,
                7,
                10

            ]

        )

        print("Generating Parameter Study Figures...")

        ParameterPlotter().generate_all(

            mass_df,

            spring_df,

            displacement_df

        )

        print("\nParameter Study Completed Successfully.\n")

    except Exception as e:

        print("\nParameter Study Failed!\n")

        print(e)

    print("=" * 70)
    print("PROJECT FINISHED SUCCESSFULLY")
    print("=" * 70)
    print()


if __name__ == "__main__":

    main()