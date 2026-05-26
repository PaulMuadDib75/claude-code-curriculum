# CEC Voltage Drop Calculator

A Flask web application that calculates conductor voltage drop for single-phase and three-phase branch circuits and checks compliance against the Canadian Electrical Code. Enter your circuit parameters and the tool returns the voltage drop in volts and as a percentage, a CEC pass/fail result, and a recommended minimum conductor size when the circuit fails.

---

## CEC References

| Reference | Description |
|---|---|
| Rule 8-102 | Voltage drop limits — 3% maximum for branch circuits, 5% maximum total from service to load |
| Table D3 | Conductor DC resistance values (Ω/km at 75°C) used in voltage drop calculations |

---

## Conductor Sizes and System Voltages

**Conductor sizes supported** (copper and aluminum):

| AWG / kcmil range | Sizes included |
|---|---|
| Small AWG | 14, 12, 10, 8, 6 AWG |
| Large AWG | 4, 3, 2, 1 AWG |
| Ought sizes | 1/0, 2/0, 3/0, 4/0 AWG |
| kcmil | 250, 300, 350, 500, 750 kcmil |

**System voltages:** Any positive value is accepted. Typical Canadian values: 120 V, 208 V, 240 V, 347 V, 600 V.

---

## Installation and Setup

Requires Python 3.10 or later.

```bash
# 1. Clone or download the project folder, then navigate into it
cd voltage-drop-calculator

# 2. (Recommended) Create a virtual environment
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS / Linux

# 3. Install dependencies
pip install -r requirements.txt

# 4. Start the development server
python app.py
```

Open `http://127.0.0.1:5000` in a browser.

---

## Running the Tests

```bash
python -m unittest tests/test_calculator.py -v
```

---

## Project Structure

```
voltage-drop-calculator/
├── app.py                  # Flask routes
├── calculations.py         # Voltage drop formulas and recommendation logic
├── data/
│   └── cec_tables.py       # CEC Table D3 resistance values
├── templates/
│   └── index.html          # Web interface
├── static/
│   └── style.css           # Stylesheet
├── tests/
│   └── test_calculator.py  # Unit tests
└── requirements.txt
```

---

## Note on CEC Data

Resistance values in `data/cec_tables.py` are based on CEC Table D3. These values should be verified against a current edition of the Canadian Electrical Code, Part I (CSA C22.1) before use in any design or engineering application. This tool is intended as a calculation aid, not a substitute for professional review.
