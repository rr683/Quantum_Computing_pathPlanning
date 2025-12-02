from __future__ import annotations
from dataclasses import dataclass
from typing import List, Tuple, Set

Coord = Tuple[int, int]  # (row, col)


@dataclass
class GridWorld:
    width: int
    height: int
    start: Coord
    goal: Coord
    obstacles: Set[Coord]

    def in_bounds(self, cell: Coord) -> bool:
        r, c = cell
        return 0 <= r < self.height and 0 <= c < self.width

    def is_free(self, cell: Coord) -> bool:
        return self.in_bounds(cell) and cell not in self.obstacles

    def neighbors(self, cell: Coord) -> List[Coord]:
        r, c = cell
        candidates = [(r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)]
        return [p for p in candidates if self.is_free(p)]

    def index(self, cell: Coord) -> int:
        """Map (row, col) -> integer index i in [0, N-1]."""
        r, c = cell
        return r * self.width + c

    def coord(self, idx: int) -> Coord:
        """Inverse mapping: index -> (row, col)."""
        return divmod(idx, self.width)

    @property
    def n_cells(self) -> int:
        return self.width * self.height

    def pretty_print_path(self, path: List[Coord]) -> None:
        """ASCII visualization of a path."""
        path_set = set(path)
        for r in range(self.height):
            row_chars = []
            for c in range(self.width):
                cell = (r, c)
                if cell == self.start:
                    ch = "S"
                elif cell == self.goal:
                    ch = "G"
                elif cell in self.obstacles:
                    ch = "#"
                elif cell in path_set:
                    ch = "*"
                else:
                    ch = "."
                row_chars.append(ch)
            print(" ".join(row_chars))
        print()
