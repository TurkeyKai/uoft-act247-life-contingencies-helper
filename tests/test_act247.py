"""Unit tests for uoft-act247-life-contingencies-helper."""

from __future__ import annotations

import unittest

from act247_helper import (
    LifeContingencyTable,
    fractional_death_prob_cf,
    fractional_death_prob_udd,
    joint_life_whole_life,
    last_survivor_whole_life,
)


class TestACT247Helper(unittest.TestCase):
    def test_prospective_equals_recursive_reserve(self) -> None:
        tbl = LifeContingencyTable(interest_rate=0.05)
        for t in (1, 5, 10, 20):
            prosp = tbl.net_premium_reserve_prospective(35, t)
            rec = tbl.net_premium_reserve_recursive(35, t)
            self.assertAlmostEqual(prosp, rec, places=9)

    def test_fractional_ages_and_joint_life_identity(self) -> None:
        # For 0 < s < 1 and 0 < q < 1, CF mortality > UDD mortality
        self.assertGreater(fractional_death_prob_cf(0.10, 0.5), fractional_death_prob_udd(0.10, 0.5))
        tbl = LifeContingencyTable(interest_rate=0.05)
        a_xy = joint_life_whole_life(tbl, 40, 45)
        a_bar = last_survivor_whole_life(tbl, 40, 45)
        self.assertAlmostEqual(a_xy + a_bar, tbl.A_x(40) + tbl.A_x(45), places=12)
        self.assertGreater(a_xy, a_bar)


if __name__ == "__main__":
    unittest.main()
