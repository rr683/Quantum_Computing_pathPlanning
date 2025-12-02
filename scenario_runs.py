from __future__ import annotations
from dataclasses import dataclass
from typing import List

from grid_world import GridWorld, Coord


@dataclass
class Scenario:
    name: str
    grid: GridWorld
    T_max: int


def simple_3x3_center_block() -> Scenario:
    grid = GridWorld(
        width=3,
        height=3,
        start=(0, 0),
        goal=(2, 2),
        obstacles={(1, 1)},
    )
    # Manhattan distance without obstacle is 4; allow a bit extra
    return Scenario(name="3x3_center_block", grid=grid, T_max=4)


def corridor_4x4() -> Scenario:
    # A narrow corridor forcing a detour
    obstacles = {
        (1, 0), (1, 1), (1, 2),
        (2, 1), (2, 2), (2, 3),
    }
    grid = GridWorld(
        width=4,
        height=4,
        start=(0, 0),
        goal=(3, 3),
        obstacles=obstacles,
    )
    # Shortest path is a bit longer; T_max=6 should be safe
    return Scenario(name="4x4_corridor", grid=grid, T_max=6)


def zigzag_4x4() -> Scenario:
    obstacles = {(1, 1), (1, 2), (2, 1), (2, 2)}
    grid = GridWorld(
        width=4,
        height=4,
        start=(0, 0),
        goal=(3, 3),
        obstacles=obstacles,
    )
    return Scenario(name="4x4_zigzag", grid=grid, T_max=6)


def tiny_2x2() -> Scenario:
    """
    A tiny 2x2 grid for testing quantum solvers on local simulators.
    Grid: 2x2 = 4 cells.
    T_max = 2 (3 time steps).
    Total variables = 4 * 3 = 12 qubits.
    """
    grid = GridWorld(
        width=2,
        height=2,
        start=(0, 0),
        goal=(1, 1),
        obstacles=set(),
    )
    return Scenario(name="2x2_tiny", grid=grid, T_max=2)


def all_scenarios() -> List[Scenario]:
    # NOTE: The larger scenarios (3x3, 4x4) require too many qubits (45+)
    # for a local statevector simulator, causing memory errors.
    # We only return the tiny scenario for demonstration.
    return [
        tiny_2x2(),
        simple_3x3_center_block(),
        # corridor_4x4(),
        # zigzag_4x4(),
    ]
