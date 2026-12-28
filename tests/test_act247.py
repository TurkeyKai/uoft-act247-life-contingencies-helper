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

    def test_whole_life_insurance_annuity_identity(self) -> None:
        # Classic SOA identity: A_x + d * a_due_x == 1
        i = 0.05
        d = i / (1.0 + i)
        tbl = LifeContingencyTable(interest_rate=i)
        for age in (25, 40, 65):
            self.assertAlmostEqual(tbl.A_x(age) + d * tbl.a_ddot_x(age), 1.0, places=9)

    def test_fractional_age_cf_vs_udd_and_endpoints(self) -> None:
        # For 0 < s < 1 and 0 < q < 1, CF mortality > UDD mortality
        self.assertGreater(fractional_death_prob_cf(0.10, 0.5), fractional_death_prob_udd(0.10, 0.5))
        self.assertAlmostEqual(fractional_death_prob_udd(0.10, 0.0), 0.0, places=12)
        self.assertAlmostEqual(fractional_death_prob_cf(0.10, 0.0), 0.0, places=12)
        self.assertAlmostEqual(fractional_death_prob_udd(0.10, 1.0), 0.10, places=12)
        self.assertAlmostEqual(fractional_death_prob_cf(0.10, 1.0), 0.10, places=12)

    def test_joint_life_plus_last_survivor_identity(self) -> None:
        tbl = LifeContingencyTable(interest_rate=0.05)
        a_xy = joint_life_whole_life(tbl, 40, 45)
        a_bar = last_survivor_whole_life(tbl, 40, 45)
        self.assertAlmostEqual(a_xy + a_bar, tbl.A_x(40) + tbl.A_x(45), places=12)
        self.assertGreater(a_xy, a_bar)

    def test_reserve_starts_at_zero_and_grows_with_duration(self) -> None:
        tbl = LifeContingencyTable(interest_rate=0.05)
        v0 = tbl.net_premium_reserve_prospective(35, 0)
        v5 = tbl.net_premium_reserve_prospective(35, 5)
        v20 = tbl.net_premium_reserve_prospective(35, 20)
        self.assertAlmostEqual(v0, 0.0, places=10)
        self.assertGreater(v5, 0.0)
        self.assertGreater(v20, v5)

    def test_older_issue_age_increases_whole_life_insurance_pv(self) -> None:
        tbl = LifeContingencyTable(interest_rate=0.05)
        self.assertGreater(tbl.A_x(60), tbl.A_x(40))
        self.assertGreater(tbl.A_x(40), tbl.A_x(25))


if __name__ == "__main__":
    unittest.main()
