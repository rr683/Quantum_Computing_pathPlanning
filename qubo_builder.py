from __future__ import annotations
from typing import Dict, Tuple

from qiskit_optimization import QuadraticProgram

from grid_world import GridWorld


def var_name(i: int, t: int) -> str:
    """Helper to build variable names x_i_t."""
    return f"x_{i}_{t}"


def build_qubo_quadratic_program(
    grid: GridWorld,
    T_max: int,
    lambda_onehot: float = 10.0,
    lambda_sg: float = 10.0,
    lambda_trans: float = 5.0,
    lambda_obs: float = 10.0,
    lambda_cost: float = 1.0,
) -> QuadraticProgram:
    """
    Build a QuadraticProgram encoding the QUBO from the paper:
        H = H_onehot + H_sg + H_trans + H_obs + H_cost
    using binary variables x_{i,t}.
    """
    qp = QuadraticProgram("grid_shortest_path_qubo")
    N = grid.n_cells

    # Create variables x_{i,t}
    for t in range(T_max + 1):
        for i in range(N):
            qp.binary_var(name=var_name(i, t))

    linear: Dict[str, float] = {}
    quadratic: Dict[Tuple[str, str], float] = {}
    const = 0.0

    def add_linear(name: str, coeff: float):
        linear[name] = linear.get(name, 0.0) + coeff

    def add_quadratic(name1: str, name2: str, coeff: float):
        if name1 <= name2:
            key = (name1, name2)
        else:
            key = (name2, name1)
        quadratic[key] = quadratic.get(key, 0.0) + coeff

    # --------------------------------------------------------
    # H_onehot: lambda_onehot sum_t (sum_i x_{i,t} - 1)^2
    # --------------------------------------------------------
    for t in range(T_max + 1):
        cells_at_t = [var_name(i, t) for i in range(N)]
        # (sum_i x - 1)^2 = -sum_i x_i + 2 sum_{i<j} x_i x_j + const
        for v in cells_at_t:
            add_linear(v, -lambda_onehot)
        for idx_i in range(N):
            for idx_j in range(idx_i + 1, N):
                v_i = var_name(idx_i, t)
                v_j = var_name(idx_j, t)
                add_quadratic(v_i, v_j, 2.0 * lambda_onehot)
        const += lambda_onehot  # per timestep constant (can be dropped if desired)

    # --------------------------------------------------------
    # H_sg: lambda_sg [(1 - x_{s,0})^2 + (1 - x_{g,T_max})^2]
    #      = lambda_sg [ -x_{s,0} - x_{g,T_max} ] + const
    # --------------------------------------------------------
    start_idx = grid.index(grid.start)
    goal_idx = grid.index(grid.goal)

    start_var = var_name(start_idx, 0)
    goal_var = var_name(goal_idx, T_max)

    add_linear(start_var, -lambda_sg)
    add_linear(goal_var, -lambda_sg)
    const += 2.0 * lambda_sg

    # --------------------------------------------------------
    # H_trans: lambda_trans sum_{t=0}^{T_max-1} sum_i x_{i,t}
    #                            (1 - sum_{j in N(i)} x_{j,t+1})
    #        = lambda_trans [sum_{t,i} x_{i,t}
    #                        - sum_{t,i} sum_{j in N(i)} x_{i,t} x_{j,t+1}]
    # --------------------------------------------------------
    for t in range(T_max):
        for i in range(N):
            cell_i = grid.coord(i)
            if not grid.is_free(cell_i):
                continue  # no transitions from obstacles
            xi_t = var_name(i, t)
            # linear part: +lambda_trans * x_{i,t}
            add_linear(xi_t, lambda_trans)

            # quadratic part: -lambda_trans * x_{i,t} * x_{j,t+1} for neighbors
            for nb in grid.neighbors(cell_i):
                j = grid.index(nb)
                xj_t1 = var_name(j, t + 1)
                add_quadratic(xi_t, xj_t1, -lambda_trans)

    # --------------------------------------------------------
    # H_obs: lambda_obs sum_{k in obstacles} sum_t x_{k,t}
    # --------------------------------------------------------
    for obs in grid.obstacles:
        k = grid.index(obs)
        for t in range(T_max + 1):
            vk_t = var_name(k, t)
            add_linear(vk_t, lambda_obs)

    # --------------------------------------------------------
    # H_cost: lambda_cost sum_{t,i} x_{i,t}
    # --------------------------------------------------------
    for t in range(T_max + 1):
        for i in range(N):
            vi_t = var_name(i, t)
            add_linear(vi_t, lambda_cost)

    qp.minimize(constant=const, linear=linear, quadratic=quadratic)
    return qp
