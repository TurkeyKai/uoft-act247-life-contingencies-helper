"""UofT ACT247 / ACT348 Life Contingencies & Actuarial Notation Helper."""

from .core import (
    LifeContingencyTable,
    fractional_death_prob_cf,
    fractional_death_prob_udd,
    joint_life_whole_life,
    last_survivor_whole_life,
)

__all__ = [
    "LifeContingencyTable",
    "fractional_death_prob_udd",
    "fractional_death_prob_cf",
    "joint_life_whole_life",
    "last_survivor_whole_life",
]
