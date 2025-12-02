# Quantum Path Planning

This project explores solving the Shortest Path problem on a grid using Quantum Computing techniques. It compares a classical **A* (A-Star)** algorithm against a **Quantum Approximate Optimization Algorithm (QAOA)** and an **Exact Classical Eigensolver** by formulating the pathfinding problem as a Quadratic Unconstrained Binary Optimization (QUBO) problem.

## Features

*   **Grid World Simulation:** Configurable grids with start points, goal points, and obstacles.
*   **Classical Solver:** A* implementation for baseline performance comparison.
*   **QUBO Formulation:** Converts the pathfinding problem into a Hamiltonian with penalties for:
    *   Valid start and goal positions.
    *   Valid transitions (connectivity).
    *   Obstacle avoidance.
    *   Path length minimization.
*   **Quantum Solvers:** Uses **Qiskit** to solve the QUBO using:
    *   `NumPyMinimumEigensolver` (Exact classical solution).
    *   `QAOA` (Quantum Approximate Optimization Algorithm).
*   **Visualization:** Matplotlib plots comparing the Classical vs. Quantum paths side-by-side.

## Installation

Ensure you have Python 3.8+ installed. Install the required dependencies:

```bash
pip install qiskit qiskit-algorithms qiskit-optimization qiskit-aer matplotlib pandas numpy scipy
```

## Usage

### Running Scenarios
To run the full suite of scenarios, calculate metrics, and generate comparison plots, run:

```bash
python result_runner.py
```

This script will:
1.  Run A* (Classical).
2.  Build the QUBO model.
3.  Solve exactly (to find the theoretical best quantum result).
4.  Solve using QAOA (simulated quantum hardware).
5.  Display a summary table of metrics (path length, feasibility, approximation ratio).
6.  Open a plot window comparing the paths.

### Simple Demo
For a quick, single-file demonstration:

```bash
python main.py
```

## Project Structure

*   **`result_runner.py`**: The main entry point. Runs scenarios defined in `scenario_runs.py` and aggregates results.
*   **`scenario_runs.py`**: Defines test cases (e.g., `tiny_2x2`, `simple_3x3`).
*   **`qubo_builder.py`**: Contains the logic to translate the Grid World problem into a Quadratic Program (QUBO).
*   **`quantum_solver.py`**: Handles the interface with Qiskit algorithms (QAOA, Exact Eigensolver).
*   **`astar.py`**: Standard classical A* pathfinding algorithm.
*   **`grid_world.py`**: Class definition for the Grid, obstacles, and helper methods.
*   **`metrics.py`**: Functions to calculate path validity and approximation ratios.
*   **`plot.py`**: Matplotlib visualization utilities.

## Note on Simulation Resources
The QUBO formulation requires $N \times T$ qubits, where $N$ is the number of grid cells and $T$ is the maximum time steps.
*   **2x2 Grid:** ~12 qubits (Fast on local simulator).
*   **3x3 Grid:** ~36-45 qubits (Very memory intensive for local statevector simulators).

If running on# filepath: c:\Users\ricar\Desktop\JHUComputerScience\QuantumComputing\QuantumPathPlanning\README.md
# Quantum Path Planning

This project explores solving the Shortest Path problem on a grid using Quantum Computing techniques. It compares a classical **A* (A-Star)** algorithm against a **Quantum Approximate Optimization Algorithm (QAOA)** and an **Exact Classical Eigensolver** by formulating the pathfinding problem as a Quadratic Unconstrained Binary Optimization (QUBO) problem.

## Features

*   **Grid World Simulation:** Configurable grids with start points, goal points, and obstacles.
*   **Classical Solver:** A* implementation for baseline performance comparison.
*   **QUBO Formulation:** Converts the pathfinding problem into a Hamiltonian with penalties for:
    *   Valid start and goal positions.
    *   Valid transitions (connectivity).
    *   Obstacle avoidance.
    *   Path length minimization.
*   **Quantum Solvers:** Uses **Qiskit** to solve the QUBO using:
    *   `NumPyMinimumEigensolver` (Exact classical solution).
    *   `QAOA` (Quantum Approximate Optimization Algorithm).
*   **Visualization:** Matplotlib plots comparing the Classical vs. Quantum paths side-by-side.

## Installation

Ensure you have Python 3.8+ installed. Install the required dependencies:

```bash
pip install qiskit qiskit-algorithms qiskit-optimization qiskit-aer matplotlib pandas numpy scipy
```

## Usage

### Running Scenarios
To run the full suite of scenarios, calculate metrics, and generate comparison plots, run:

```bash
python result_runner.py
```

This script will:
1.  Run A* (Classical).
2.  Build the QUBO model.
3.  Solve exactly (to find the theoretical best quantum result).
4.  Solve using QAOA (simulated quantum hardware).
5.  Display a summary table of metrics (path length, feasibility, approximation ratio).
6.  Open a plot window comparing the paths.

### Simple Demo
For a quick, single-file demonstration:

```bash
python main.py
```

##