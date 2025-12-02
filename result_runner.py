from __future__ import annotations
from typing import Dict, Any

import pandas as pd  # optional but nice for tables

from scenario_runs import all_scenarios, Scenario
from astar import astar_search
from qubo_builder import build_qubo_quadratic_program
from quantum_solver import solve_exact, solve_qaoa, decode_path_from_solution
from metrics import (
    compute_all_metrics_for_solution,
)
from plot import plot_paths_comparison


def run_scenario(scenario: Scenario) -> Dict[str, Any]:
    grid = scenario.grid
    T_max = scenario.T_max

    print("  -> Running A*...")
    # Classical baseline
    astar_path = astar_search(grid)

    print(f"  -> Building QUBO (T_max={T_max})...")
    # Build QUBO
    qp = build_qubo_quadratic_program(grid, T_max)
    print(f"     Num variables: {qp.get_num_vars()}")

    print("  -> Solving Exact (Classical Eigensolver)...")
    # Exact solution of QUBO
    exact_result = solve_exact(qp)
    exact_path = decode_path_from_solution(grid, T_max, exact_result.variables_dict)
    print(f"     Exact Obj: {exact_result.fval}")

    print("  -> Solving QAOA (Quantum Simulator)...")
    # QAOA solution
    qaoa_result = solve_qaoa(qp, reps=2, maxiter=60)
    qaoa_path = decode_path_from_solution(grid, T_max, qaoa_result.variables_dict)
    print(f"     QAOA Obj: {qaoa_result.fval}")

    # Metrics
    exact_metrics = compute_all_metrics_for_solution(
        grid,
        astar_path=astar_path,
        solution_path=exact_path,
        exact_objective=exact_result.fval,
        solution_objective=exact_result.fval,  # same as optimal
    )
    qaoa_metrics = compute_all_metrics_for_solution(
        grid,
        astar_path=astar_path,
        solution_path=qaoa_path,
        exact_objective=exact_result.fval,
        solution_objective=qaoa_result.fval,
    )

    return {
        "scenario": scenario.name,
        "astar_path": astar_path,
        "exact_path": exact_path,
        "qaoa_path": qaoa_path,
        "exact_obj": exact_result.fval,
        "qaoa_obj": qaoa_result.fval,
        "exact_metrics": exact_metrics,
        "qaoa_metrics": qaoa_metrics,
    }


def main():
    scenarios = all_scenarios()
    rows = []

    for sc in scenarios:
        print(f"\n=== Scenario: {sc.name} ===")
        res = run_scenario(sc)

        print("A* path:", res["astar_path"])
        print("Exact path:", res["exact_path"])
        print("QAOA path:", res["qaoa_path"])
        print("Exact objective:", res["exact_obj"])
        print("QAOA objective:", res["qaoa_obj"])
        print("Exact metrics:", res["exact_metrics"])
        print("QAOA metrics:", res["qaoa_metrics"])

        # Plot comparison (A* vs QAOA)
        plot_paths_comparison(
            sc.grid,
            res["astar_path"],
            res["qaoa_path"],
            scenario_name=sc.name,
        )

        # Flatten some metrics into a tabular row
        em = res["exact_metrics"]
        qm = res["qaoa_metrics"]
        rows.append(
            {
                "scenario": sc.name,
                "astar_len": em["astar_len"],  # same baseline
                "exact_len": em["sol_len"],
                "qaoa_len": qm["sol_len"],
                "qaoa_len_diff": qm["len_diff"],
                "qaoa_feasible": qm["sol_feasible"],
                "exact_obj": res["exact_obj"],
                "qaoa_obj": res["qaoa_obj"],
                "qaoa_approx_ratio": qm["approx_ratio"],
            }
        )

    df = pd.DataFrame(rows)
    print("\n=== Summary table ===")
    print(df.to_string(index=False))


if __name__ == "__main__":
    main()
