# calculations.py — Voltage Drop Math Engine
#
# This file does all the electrical calculations.
# It has no connection to Flask — it's pure Python math.
# Think of it like a separate panel in the shop: it does one job and does it well.
#
# CEC Rule 8-102 sets the voltage drop limits:
#   - Branch circuit: maximum 3% voltage drop
#   - From service to load (combined): maximum 5%
#
# This calculator checks the 3% branch-circuit threshold.

import math  # we need math.sqrt() for the three-phase formula

from data.cec_tables import (
    COPPER_RESISTANCE_OHM_PER_KM,
    ALUMINUM_RESISTANCE_OHM_PER_KM,
    CONDUCTOR_SIZES_ORDERED,
)

# The voltage drop limit for a branch circuit — CEC Rule 8-102
BRANCH_CIRCUIT_LIMIT_PERCENT = 3.0


def calculate_single_phase_vd(R, L, I):
    """
    Calculate voltage drop for a single-phase circuit.

    Formula: VD = (2 × R × L × I) / 1000

    Why this formula:
    - R is resistance in Ω/km (from CEC Table D3)
    - L is the one-way run length in metres
    - I is the load current in amps
    - We multiply by 2 because current travels out on the line conductor
      AND returns on the neutral — two conductors, so double the resistance
    - We divide by 1000 to convert: Ω/km × metres = Ω × (metres/km)
      and since 1 km = 1000 m, dividing by 1000 gives us ohms
    - Then VD = ohms × amps = volts (Ohm's Law: V = I × R)

    Returns: voltage drop in volts (a float)
    """
    # (2 × R × L × I) / 1000
    return (2 * R * L * I) / 1000


def calculate_three_phase_vd(R, L, I):
    """
    Calculate voltage drop for a balanced three-phase circuit.

    Formula: VD = (√3 × R × L × I) / 1000

    Why √3 (square root of 3, approximately 1.732):
    - In a three-phase system, the phases are 120° apart.
    - For line-to-line voltage (what we measure phase to phase),
      the geometry of the three phases produces a √3 multiplier.
    - Unlike single-phase, we do NOT use a factor of 2 — the √3 already
      accounts for the three-conductor path geometry.

    Returns: voltage drop in volts (a float)
    """
    # (√3 × R × L × I) / 1000
    return (math.sqrt(3) * R * L * I) / 1000


def find_recommended_size(phase, system_voltage, material, length_m, load_amps):
    """
    Find the smallest conductor size that keeps voltage drop under 3%.

    This function works like walking the wire spool rack from the thinnest
    wire to the thickest — it picks the first one that does the job.

    Parameters:
    - phase:          "single" or "three"
    - system_voltage: system voltage in volts
    - material:       "copper" or "aluminum"
    - length_m:       one-way run length in metres
    - load_amps:      load current in amps

    Returns: conductor size label (e.g. "6 AWG") or None if no size works.
    """
    # Pick the right resistance table based on material
    if material == "copper":
        resistance_table = COPPER_RESISTANCE_OHM_PER_KM
    else:
        resistance_table = ALUMINUM_RESISTANCE_OHM_PER_KM

    # Walk through every conductor size, smallest to largest
    for size in CONDUCTOR_SIZES_ORDERED:
        R = resistance_table[size]  # look up resistance for this size

        # Calculate voltage drop for this candidate size
        if phase == "single":
            vd_volts = calculate_single_phase_vd(R, length_m, load_amps)
        else:
            vd_volts = calculate_three_phase_vd(R, length_m, load_amps)

        # Convert to percentage of system voltage
        vd_percent = (vd_volts / system_voltage) * 100

        # If this size passes the 3% threshold, it's our recommendation
        if vd_percent <= BRANCH_CIRCUIT_LIMIT_PERCENT:
            return size

    # If we get here, even the biggest conductor in the table doesn't pass.
    # This means the run is extremely long or the load is very high.
    return None


def calculate_voltage_drop(phase, system_voltage, material, conductor_size, length_m, load_amps):
    """
    Main calculation function — takes circuit parameters, returns all results.

    Parameters:
    - phase:          "single" or "three"
    - system_voltage: float, e.g. 120, 240, 208, 347, 600
    - material:       "copper" or "aluminum"
    - conductor_size: string key matching CEC Table D3, e.g. "12 AWG"
    - length_m:       one-way run length in metres (float)
    - load_amps:      load current in amps (float)

    Returns a dictionary with all results:
    {
        "voltage_drop_volts":    float — calculated VD in volts
        "voltage_drop_percent":  float — VD as % of system voltage
        "pass_fail":             "PASS" or "FAIL"
        "threshold_percent":     3.0   — the CEC Rule 8-102 limit
        "resistance_ohm_per_km": float — the R value used (for transparency)
        "formula_used":          string — human-readable formula description
        "recommendation":        None if PASS, conductor size string if FAIL
    }
    """
    # Step 1: pick the right resistance table
    if material == "copper":
        resistance_table = COPPER_RESISTANCE_OHM_PER_KM
    else:
        resistance_table = ALUMINUM_RESISTANCE_OHM_PER_KM

    # Step 2: look up resistance for the selected conductor size
    R = resistance_table[conductor_size]  # Ω/km at 75°C

    # Step 3: apply the correct voltage drop formula based on phase
    if phase == "single":
        vd_volts = calculate_single_phase_vd(R, length_m, load_amps)
        formula_used = "VD = (2 × R × L × I) / 1000  [single-phase]"
    else:
        vd_volts = calculate_three_phase_vd(R, length_m, load_amps)
        formula_used = "VD = (√3 × R × L × I) / 1000  [three-phase]"

    # Step 4: convert voltage drop to a percentage of system voltage
    vd_percent = (vd_volts / system_voltage) * 100

    # Step 5: compare against the 3% CEC limit — pass or fail?
    if vd_percent <= BRANCH_CIRCUIT_LIMIT_PERCENT:
        pass_fail = "PASS"
        recommendation = None  # no recommendation needed when it passes
    else:
        pass_fail = "FAIL"
        # Find the smallest conductor that would pass
        recommendation = find_recommended_size(
            phase, system_voltage, material, length_m, load_amps
        )

    # Step 6: package everything up and return
    return {
        "voltage_drop_volts":    round(vd_volts, 2),
        "voltage_drop_percent":  round(vd_percent, 2),
        "pass_fail":             pass_fail,
        "threshold_percent":     BRANCH_CIRCUIT_LIMIT_PERCENT,
        "resistance_ohm_per_km": R,
        "formula_used":          formula_used,
        "recommendation":        recommendation,
    }
