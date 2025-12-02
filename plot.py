from __future__ import annotations
from typing import List, Optional

import matplotlib.pyplot as plt

from grid_world import GridWorld, Coord


def plot_grid(
    grid: GridWorld,
    path: Optional[List[Coord]] = None,
    ax: Optional[plt.Axes] = None,
    title: Optional[str] = None,
):
    """
    Visualize the grid using matplotlib.
    Obstacles = filled squares, free cells = empty,
    path cells are overlayed, start/goal highlighted.
    """
    if ax is None:
        fig, ax = plt.subplots()

    # Build a matrix for obstacles (1) vs free (0)
    data = [[0] * grid.width for _ in range(grid.height)]
    for (r, c) in grid.obstacles:
        if 0 <= r < grid.height and 0 <= c < grid.width:
            data[r][c] = 1

    # Show obstacles as an image
    ax.imshow(data, origin="upper", cmap="gray_r")  # 1=black (obstacle), 0=white (free)

    # Overlay path
    if path is not None:
        pr = [r for (r, c) in path]
        pc = [c for (r, c) in path]
        ax.plot(pc, pr, linestyle="-", marker="o")

    # Mark start and goal
    sr, sc = grid.start
    gr, gc = grid.goal
    ax.scatter([sc], [sr], marker="s", s=120, label="Start")
    ax.scatter([gc], [gr], marker="*", s=150, label="Goal")

    ax.set_xticks(range(grid.width))
    ax.set_yticks(range(grid.height))
    ax.set_xticklabels(range(grid.width))
    ax.set_yticklabels(range(grid.height))
    ax.grid(True, which="both", linestyle="--", linewidth=0.5)
    ax.invert_yaxis()

    if title:
        ax.set_title(title)

    ax.legend(loc="best")


def plot_paths_comparison(
    grid: GridWorld,
    astar_path: Optional[List[Coord]],
    q_path: Optional[List[Coord]],
    scenario_name: str,
):
    """
    Side-by-side plot: A* path vs quantum / QUBO path.
    """
    fig, axes = plt.subplots(1, 2, figsize=(10, 4))

    plot_grid(grid, astar_path, ax=axes[0], title=f"{scenario_name} - A*")
    plot_grid(grid, q_path, ax=axes[1], title=f"{scenario_name} - Quantum")

    plt.tight_layout()
    plt.show()
