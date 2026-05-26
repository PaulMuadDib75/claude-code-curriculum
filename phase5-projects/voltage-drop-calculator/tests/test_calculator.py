# tests/test_calculator.py
#
# Automated tests for the voltage drop calculator.
#
# Think of these tests like a commissioning checklist — before you energise
# a panel you check each circuit with a meter. These tests do the same thing
# for the calculation code: they feed in known inputs and verify the output
# is exactly what CEC math says it should be.
#
# unittest is Python's built-in testing module — no extra packages needed.
# Each method that starts with "test_" is run automatically when you
# execute this file.

import sys
import os
import unittest

# This line adds the project root folder to Python's search path.
# Without it, Python can't find calculations.py when running from
# inside the tests/ subfolder.
# os.path.abspath(__file__) → full path to this test file
# os.path.dirname(...)       → the tests/ folder
# os.path.dirname(...)       → the project root (one level up)
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from calculations import calculate_voltage_drop


class TestCalculateVoltageDrop(unittest.TestCase):
    """
    Tests for the calculate_voltage_drop() function.

    Each test method checks one specific scenario.
    self.assertEqual checks that two values are exactly equal.
    self.assertAlmostEqual checks that two floats are equal within a tolerance.
    self.assertIsNone / self.assertIsNotNone check for None values.
    """

    # ------------------------------------------------------------------
    # Test 1: Single-phase, 240 V, Copper, 10 AWG, 30 m, 20 A
    #
    # Manual check:
    #   R  = 4.16 Ω/km  (CEC Table D3, copper, 10 AWG)
    #   VD = (2 × 4.16 × 30 × 20) / 1000 = 4.99 V
    #   %  = (4.99 / 240) × 100 = 2.08%
    #   Result: PASS  (2.08% < 3.0% limit)
    # ------------------------------------------------------------------
    def test_single_phase_copper_pass(self):
        result = calculate_voltage_drop(
            phase="single",
            system_voltage=240,
            material="copper",
            conductor_size="10 AWG",
            length_m=30,
            load_amps=20,
        )

        self.assertAlmostEqual(result["voltage_drop_volts"],   4.99, places=1)
        self.assertAlmostEqual(result["voltage_drop_percent"], 2.08, places=1)
        self.assertEqual(result["pass_fail"], "PASS")
        # A passing result must not include a conductor recommendation
        self.assertIsNone(result["recommendation"])

    # ------------------------------------------------------------------
    # Test 2: Single-phase, 120 V, Aluminum, 12 AWG, 60 m, 15 A
    #
    # Manual check:
    #   R  = 10.80 Ω/km  (CEC Table D3, aluminum, 12 AWG)
    #   VD = (2 × 10.80 × 60 × 15) / 1000 = 19.44 V
    #   %  = (19.44 / 120) × 100 = 16.2%
    #   Result: FAIL  (16.2% >> 3.0% limit)
    #   Recommended: 4 AWG aluminum (smallest size that passes)
    # ------------------------------------------------------------------
    def test_single_phase_aluminum_fail_with_recommendation(self):
        result = calculate_voltage_drop(
            phase="single",
            system_voltage=120,
            material="aluminum",
            conductor_size="12 AWG",
            length_m=60,
            load_amps=15,
        )

        self.assertAlmostEqual(result["voltage_drop_volts"],   19.44, places=1)
        self.assertAlmostEqual(result["voltage_drop_percent"], 16.2,  places=1)
        self.assertEqual(result["pass_fail"], "FAIL")
        # A failing result must always include a recommended conductor size
        self.assertIsNotNone(result["recommendation"])
        self.assertEqual(result["recommendation"], "4 AWG")

    # ------------------------------------------------------------------
    # Test 3: Three-phase, 208 V, Copper, 6 AWG, 75 m, 40 A
    #
    # Manual check:
    #   R  = 1.65 Ω/km  (CEC Table D3, copper, 6 AWG)
    #   VD = (√3 × 1.65 × 75 × 40) / 1000 = 8.57 V
    #   %  = (8.57 / 208) × 100 = 4.12%
    #   Result: FAIL  (4.12% > 3.0% limit)
    #   Recommended: 4 AWG copper (smallest size that passes for these params)
    # ------------------------------------------------------------------
    def test_three_phase_copper_fail_with_recommendation(self):
        result = calculate_voltage_drop(
            phase="three",
            system_voltage=208,
            material="copper",
            conductor_size="6 AWG",
            length_m=75,
            load_amps=40,
        )

        self.assertAlmostEqual(result["voltage_drop_volts"],   8.57, places=1)
        self.assertAlmostEqual(result["voltage_drop_percent"], 4.12, places=1)
        self.assertEqual(result["pass_fail"], "FAIL")
        self.assertIsNotNone(result["recommendation"])
        self.assertEqual(result["recommendation"], "4 AWG")

    # ------------------------------------------------------------------
    # Test 4: Boundary — single-phase result that lands just under 3%
    #
    # This test confirms the 3% threshold is applied correctly at the edge.
    # A circuit that passes by only 0.02% should still be reported as PASS.
    #
    # Parameters chosen so VD% works out to exactly 2.98%:
    #   Single-phase, 240 V, Copper, 10 AWG, 43 m, 20 A
    #
    # Manual check:
    #   R  = 4.16 Ω/km
    #   VD = (2 × 4.16 × 43 × 20) / 1000 = 7.16 V
    #   %  = (7.16 / 240) × 100 = 2.98%
    #   Result: PASS  (2.98% < 3.0% limit — just barely)
    # ------------------------------------------------------------------
    def test_single_phase_boundary_just_under_3_percent(self):
        result = calculate_voltage_drop(
            phase="single",
            system_voltage=240,
            material="copper",
            conductor_size="10 AWG",
            length_m=43,
            load_amps=20,
        )

        self.assertAlmostEqual(result["voltage_drop_volts"],   7.16, places=1)
        self.assertAlmostEqual(result["voltage_drop_percent"], 2.98, places=1)
        self.assertEqual(result["pass_fail"], "PASS")
        # Sitting just under the limit — no recommendation needed
        self.assertIsNone(result["recommendation"])
        # Explicitly confirm we are below the threshold
        self.assertLess(result["voltage_drop_percent"], 3.0)


# This block runs the tests when you execute the file directly:
#   python tests/test_calculator.py
#
# The verbosity=2 setting prints each test name and its result (pass/fail)
# instead of just a single dot per test.
if __name__ == "__main__":
    unittest.main(verbosity=2)
