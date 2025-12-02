from __future__ import annotations

from grid_world import GridWorld
from astar import astar_search
from qubo_builder import build_qubo_quadratic_program
from quantum_solver import solve_exact, solve_qaoa, decode_path_from_solution


def demo():
    # Simple 3x3 grid example
    grid = GridWorld(
        width=3,
        height=3,
        start=(0, 0),
        goal=(2, 2),
        obstacles=set(),  # center blocked
    )

    print("=== Classical A* path ===")
    astar_path = astar_search(grid)
    if astar_path is None:
        print("No path found by A*.")
    else:
        print("A* path:", astar_path)
        print("A* length:", len(astar_path) - 1)
        grid.pretty_print_path(astar_path)

    # Reasonable T_max for this tiny grid
    T_max = 4

    print("=== Building QUBO ===")
    qp = build_qubo_quadratic_program(grid, T_max)
    print("Number of variables:", qp.get_num_vars())

    print("=== Solving exactly (classical) ===")
    exact_result = solve_exact(qp)
    print("Exact result objective:", exact_result.fval)
    exact_path = decode_path_from_solution(
        grid, T_max, exact_result.variables_dict
    )
    print("Decoded exact path:", exact_path)
    if exact_path:
        grid.pretty_print_path(exact_path)

    print("=== Solving with QAOA (simulator) ===")
    qaoa_result = solve_qaoa(qp, reps=2, maxiter=50)
    print("QAOA result objective:", qaoa_result.fval)
    qaoa_path = decode_path_from_solution(
        grid, T_max, qaoa_result.variables_dict
    )
    print("Decoded QAOA path:", qaoa_path)
    if qaoa_path:
        grid.pretty_print_path(qaoa_path)


if __name__ == "__main__":
    demo()
