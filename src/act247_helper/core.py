"""Core ACT247/ACT348 life contingencies: survival laws, fractional ages, reserves & joint-life."""

from __future__ import annotations

import math


def fractional_death_prob_udd(q_x: float, s: float) -> float:
    """Uniform Distribution of Deaths (UDD): _s q_x = s * q_x for 0 <= s <= 1."""
    if not (0.0 <= s <= 1.0):
        raise ValueError("s must lie in [0, 1].")
    return s * q_x


def fractional_death_prob_cf(q_x: float, s: float) -> float:
    """Constant Force of Mortality (CF): _s q_x = 1 - (1 - q_x)^s for 0 <= s <= 1."""
    if not (0.0 <= s <= 1.0):
        raise ValueError("s must lie in [0, 1].")
    return 1.0 - ((1.0 - q_x) ** s)


class LifeContingencyTable:
    """Standard Makeham life table supporting ACT247/ACT348 formulas & net premium reserves."""

    def __init__(
        self,
        interest_rate: float = 0.05,
        a: float = 0.00022,
        b: float = 2.7e-6,
        c: float = 1.124,
        omega: int = 115,
    ) -> None:
        self.i = interest_rate
        self.v = 1.0 / (1.0 + interest_rate)
        self.d = interest_rate / (1.0 + interest_rate)
        self.a, self.b, self.c, self.omega = a, b, c, omega

        self.lx: list[float] = [0.0] * (omega + 1)
        self.lx[0] = 100_000.0
        for x in range(omega):
            self.lx[x + 1] = self.lx[x] * self.t_p_x(x, 1.0)
        self.lx[omega] = 0.0
        self.dx = [self.lx[x] - self.lx[x + 1] for x in range(omega)]
        self.qx = [self.dx[x] / self.lx[x] if self.lx[x] > 0 else 1.0 for x in range(omega)]

        self.D = [self.lx[x] * (self.v ** x) for x in range(omega + 1)]
        self.C = [self.dx[x] * (self.v ** (x + 1)) for x in range(omega)]
        self.N = [0.0] * (omega + 1)
        self.M = [0.0] * (omega + 1)
        an = am = 0.0
        for x in range(omega - 1, -1, -1):
            an += self.D[x]
            am += self.C[x]
            self.N[x] = an
            self.M[x] = am

    def t_p_x(self, x: int, t: float) -> float:
        ln_c = math.log(self.c)
        return math.exp(-(self.a * t + (self.b / ln_c) * (self.c ** x) * ((self.c ** t) - 1.0)))

    def A_x(self, x: int) -> float:
        return self.M[x] / self.D[x]

    def a_ddot_x(self, x: int) -> float:
        return self.N[x] / self.D[x]

    def P_x(self, x: int) -> float:
        """Net level annual premium for $1 whole life insurance issued at age x."""
        return self.A_x(x) / self.a_ddot_x(x)

    def net_premium_reserve_prospective(self, issue_age: int, t: int) -> float:
        """Prospective net premium reserve _t V_x = A_{x+t} - P_x * a_ddot_{x+t}."""
        return self.A_x(issue_age + t) - self.P_x(issue_age) * self.a_ddot_x(issue_age + t)

    def net_premium_reserve_recursive(self, issue_age: int, t: int) -> float:
        """Compute _t V_x forward from _0 V_x = 0 via discrete Thiele/Fackler recursion."""
        v_cur = 0.0
        px_prem = self.P_x(issue_age)
        for k in range(t):
            age = issue_age + k
            q = self.qx[age]
            p = 1.0 - q
            v_cur = ((v_cur + px_prem) * (1.0 + self.i) - q) / p
        return v_cur


def joint_life_whole_life(table: LifeContingencyTable, x: int, y: int) -> float:
    """Net single premium A_{xy} for independent joint-life (first-to-die) whole life."""
    max_t = min(table.omega - x, table.omega - y)
    apv = 0.0
    for k in range(max_t):
        p_surv_k = (table.lx[x + k] / table.lx[x]) * (table.lx[y + k] / table.lx[y])
        p_surv_k1 = (table.lx[x + k + 1] / table.lx[x]) * (table.lx[y + k + 1] / table.lx[y])
        prob_fail_in_k = p_surv_k - p_surv_k1
        apv += (table.v ** (k + 1)) * prob_fail_in_k
    return apv


def last_survivor_whole_life(table: LifeContingencyTable, x: int, y: int) -> float:
    """Net single premium A_{xy-bar} = A_x + A_y - A_{xy}."""
    return table.A_x(x) + table.A_x(y) - joint_life_whole_life(table, x, y)
