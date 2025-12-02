from __future__ import annotations
from typing import Dict, List, Optional

from qiskit_optimization import QuadraticProgram
from qiskit_optimization.algorithms import MinimumEigenOptimizer
from qiskit_algorithms import NumPyMinimumEigensolver, QAOA
from qiskit_algorithms.optimizers import COBYLA
import warnings
from scipy.sparse import SparseEfficiencyWarning

# Suppress sparse warnings that can slow down execution/output
warnings.simplefilter('ignore', category=SparseEfficiencyWarning)

# Try to import a valid Sampler.
# Priority: qiskit_aer (fastest) -> StatevectorSampler (V2) -> Sampler (V1)
try:
    from qiskit_aer.primitives import Sampler as AerSampler
    SAMPLER_CLASS = AerSampler
    print("Using qiskit_aer.primitives.Sampler")
except ImportError:
    try:
        from qiskit.primitives import StatevectorSampler
        SAMPLER_CLASS = StatevectorSampler
        print("Using qiskit.primitives.StatevectorSampler")
    except ImportError:
        # Fallback for older Qiskit versions
        from qiskit.primitives import Sampler
        SAMPLER_CLASS = Sampler
        print("Using qiskit.primitives.Sampler (V1)")

from grid_world import GridWorld
from qubo_builder import var_name


def solve_exact(qp: QuadraticProgram):
    """Solve QUBO exactly using NumPyMinimumEigensolver."""
    exact_solver = MinimumEigenOptimizer(NumPyMinimumEigensolver())
    result = exact_solver.solve(qp)
    return result


def solve_qaoa(
    qp: QuadraticProgram,
    reps: int = 1,  # Reduced reps to save memory
    maxiter: int = 50,
):
    """Solve QUBO approximately using QAOA on a simulator."""
    try:
        sampler = SAMPLER_CLASS()
        optimizer = COBYLA(maxiter=maxiter)
        qaoa = QAOA(sampler=sampler, reps=reps, optimizer=optimizer)
        qaoa_solver = MinimumEigenOptimizer(qaoa)
        result = qaoa_solver.solve(qp)
        return result
    except Exception as e:
        print(f"QAOA failed with error: {e}")
        print("Falling back to exact solver for demonstration.")
        return solve_exact(qp)


def decode_path_from_solution(
    grid: GridWorld,
    T_max: int,
    solution_vars: Dict[str, float],
) -> Optional[List[tuple]]:
    """
    Given a solution (variables_dict from qiskit_optimization),
    decode the active x_{i,t} variables into a time-ordered path.
    """
    path: List[tuple] = []
    for t in range(T_max + 1):
        active_cells = []
        for i in range(grid.n_cells):
            name = var_name(i, t)
            val = solution_vars.get(name, 0.0)
            if val > 0.5:  # treat as 1
                active_cells.append(grid.coord(i))
        if len(active_cells) == 1:
            path.append(active_cells[0])
        elif len(active_cells) == 0:
            return None
        else:
            # multiple active cells; for now, pick the first
            path.append(active_cells[0])
    return path
