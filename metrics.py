from __future__ import annotations
from typing import Dict, List, Optional

from grid_world import GridWorld, Coord
from astar import astar_search


def path_length(path: Optional[List[Coord]]) -> Optional[int]:
    if path is None:
        return None
    return max(0, len(path) - 1)


def path_valid(grid: GridWorld, path: Optional[List[Coord]]) -> bool:
    """Check basic feasibility: start, goal, adjacency, no obstacles."""
    if path is None or len(path) == 0:
        return False

    if path[0] != grid.start or path[-1] != grid.goal:
        return False

    for cell in path:
        if not grid.is_free(cell):
            return False

    for a, b in zip(path[:-1], path[1:]):
        if b not in grid.neighbors(a):
            return False

    return True


def approximation_ratio(
    optimal_cost: Optional[float],
    candidate_cost: Optional[float],
) -> Optional[float]:
    """Return candidate_cost / optimal_cost if both defined, else None."""
    if optimal_cost is None or candidate_cost is None:
        return None
    if optimal_cost == 0:
        return None
    return candidate_cost / optimal_cost


def compute_all_metrics_for_solution(
    grid: GridWorld,
    astar_path: Optional[List[Coord]],
    solution_path: Optional[List[Coord]],
    exact_objective: Optional[float],
    solution_objective: Optional[float],
) -> Dict[str, Optional[float]]:
    """
    Bundle common metrics into a dict for easier tabulation.
    """
    a_len = path_length(astar_path)
    s_len = path_length(solution_path)

    return {
        "astar_len": a_len,
        "sol_len": s_len,
        "sol_feasible": float(path_valid(grid, solution_path)),
        "len_diff": None if (a_len is None or s_len is None) else (s_len - a_len),
        "approx_ratio": approximation_ratio(exact_objective, solution_objective),
    }


def compute_astar_baseline(grid: GridWorld) -> Dict[str, Optional[float]]:
    """Convenience: compute A* path and length."""
    path = astar_search(grid)
    return {
        "astar_path": path,
        "astar_len": path_length(path),
    }
