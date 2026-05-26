# CEC Table D3 — Conductor Resistance Values
# Source: Canadian Electrical Code, Part I, Table D3
# Values are DC resistance at 75°C in ohms per kilometre (Ω/km)
# Used for voltage drop calculations per CEC Rule 8-102
#
# IMPORTANT: Do not modify these values without verifying against
# a current edition of the CEC and asking the user first.

# Copper conductor resistance — Ω/km at 75°C
COPPER_RESISTANCE_OHM_PER_KM = {
    "14 AWG":    10.50,
    "12 AWG":     6.61,
    "10 AWG":     4.16,
    "8 AWG":      2.62,
    "6 AWG":      1.65,
    "4 AWG":      1.04,
    "3 AWG":      0.824,
    "2 AWG":      0.653,
    "1 AWG":      0.518,
    "1/0 AWG":    0.411,
    "2/0 AWG":    0.326,
    "3/0 AWG":    0.258,
    "4/0 AWG":    0.205,
    "250 kcmil":  0.174,
    "300 kcmil":  0.145,
    "350 kcmil":  0.124,
    "500 kcmil":  0.0869,
    "750 kcmil":  0.0578,
}

# Aluminum conductor resistance — Ω/km at 75°C
ALUMINUM_RESISTANCE_OHM_PER_KM = {
    "14 AWG":    17.20,
    "12 AWG":    10.80,
    "10 AWG":     6.82,
    "8 AWG":      4.30,
    "6 AWG":      2.70,
    "4 AWG":      1.70,
    "3 AWG":      1.35,
    "2 AWG":      1.07,
    "1 AWG":      0.848,
    "1/0 AWG":    0.672,
    "2/0 AWG":    0.533,
    "3/0 AWG":    0.423,
    "4/0 AWG":    0.336,
    "250 kcmil":  0.285,
    "300 kcmil":  0.237,
    "350 kcmil":  0.203,
    "500 kcmil":  0.142,
    "750 kcmil":  0.0948,
}

# Conductor sizes listed from smallest to largest.
# This order is used by the recommendation engine — it walks this list
# to find the first (smallest) conductor that meets the 3% threshold.
CONDUCTOR_SIZES_ORDERED = [
    "14 AWG",
    "12 AWG",
    "10 AWG",
    "8 AWG",
    "6 AWG",
    "4 AWG",
    "3 AWG",
    "2 AWG",
    "1 AWG",
    "1/0 AWG",
    "2/0 AWG",
    "3/0 AWG",
    "4/0 AWG",
    "250 kcmil",
    "300 kcmil",
    "350 kcmil",
    "500 kcmil",
    "750 kcmil",
]
