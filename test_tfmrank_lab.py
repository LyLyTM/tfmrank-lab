import unittest
from fractions import Fraction

import tfmrank_lab as lab


class TestGrid(unittest.TestCase):
    def test_cells(self):
        self.assertEqual(lab.grid_cells(), 56)

    def test_config_cells(self):
        self.assertEqual(lab.config_cells(), 1568)


class TestAccuracyGap(unittest.TestCase):
    def test_gap_exact(self):
        self.assertEqual(lab.lite_gap(), Fraction(17, 2000))

    def test_retention(self):
        self.assertEqual(lab.lite_retention(), Fraction(7082, 7167))
        self.assertGreater(lab.lite_retention(), Fraction(98, 100))

    def test_headroom_share(self):
        self.assertEqual(lab.gap_headroom_share(), Fraction(85, 2833))

    def test_concentration(self):
        self.assertEqual(lab.gap_concentration(8), Fraction(17, 250))
        self.assertEqual(lab.gap_concentration(56), Fraction(119, 250))

    def test_rounding_units(self):
        self.assertEqual(lab.rounding_units(), 85)


class TestSpeed(unittest.TestCase):
    def test_lite_vs_full(self):
        self.assertEqual(lab.lite_vs_full_speed(), Fraction(487, 73))

    def test_time_fractions(self):
        self.assertEqual(lab.time_fraction(lab.SPEEDUP_FULL), Fraction(10, 73))
        self.assertEqual(lab.time_fraction(lab.SPEEDUP_LITE), Fraction(10, 487))

    def test_extra_saving(self):
        self.assertEqual(lab.extra_baseline_saving(), Fraction(4140, 35551))

    def test_query_equivalents(self):
        self.assertEqual(lab.query_equivalents(lab.SPEEDUP_FULL),
                         Fraction(1600, 73))
        self.assertEqual(lab.query_equivalents(lab.SPEEDUP_LITE),
                         Fraction(1600, 487))


class TestAmortisation(unittest.TestCase):
    def test_no_prep_recovers_marginal(self):
        self.assertEqual(lab.amortized_speedup(160, 0, lab.SPEEDUP_FULL),
                         lab.SPEEDUP_FULL)

    def test_prep_equal_to_batch(self):
        # Prep = 160 query-equivalents halves-ish the 160-query speedup.
        eff = lab.amortized_speedup(160, 160, lab.SPEEDUP_FULL)
        self.assertLess(eff, 1)

    def test_large_batch_approaches_marginal(self):
        eff = lab.amortized_speedup(10 ** 7, 1600, lab.SPEEDUP_FULL)
        self.assertLess(eff, lab.SPEEDUP_FULL)
        self.assertGreater(eff, Fraction(72, 10))


if __name__ == "__main__":
    unittest.main()
