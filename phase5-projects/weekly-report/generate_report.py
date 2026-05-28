# generate_report.py
# Reads weekly_log.csv and generates a formatted PDF maintenance report.
# Uses fpdf2 for PDF creation and Python's built-in csv module for reading the data.

import csv                          # Built-in: reads CSV files row by row
from fpdf import FPDF               # Third-party: builds the PDF (install with: pip install fpdf2)
from datetime import datetime       # Built-in: used to get today's date for the filename
from collections import defaultdict # Built-in: like a tally sheet that starts every new entry at 0


# ---------------------------------------------------------------------------
# STEP 1: READ THE CSV FILE
# ---------------------------------------------------------------------------
# csv.DictReader reads the file and labels each value by its column header.
# Think of it like wire labels — instead of "column 3", you say row["Hours"].
# Each row comes back as a dictionary: {"Plant": "Pulp Mill", "Hours": "4", ...}

INPUT_FILE = "weekly_log.csv"

rows = []  # This list will hold every row from the CSV as a dictionary

with open(INPUT_FILE, newline="") as csvfile:
    reader = csv.DictReader(csvfile)  # DictReader labels each value by column name
    for row in reader:
        rows.append(row)              # Add each row-dictionary to our list


# ---------------------------------------------------------------------------
# STEP 2: CALCULATE SUMMARIES
# ---------------------------------------------------------------------------
# We loop through the rows once and build three totals at the same time.
# defaultdict(int) is like a blank tally sheet — any new entry automatically
# starts at 0 so you never get a "KeyError" when you first add to it.

total_hours = 0                          # Running total for the whole week
hours_by_plant = defaultdict(int)        # Tally sheet: plant name → total hours
hours_by_equipment = defaultdict(int)    # Tally sheet: equipment name → total hours

for row in rows:
    hours = int(row["Hours"])            # CSV stores everything as text; cast to number
    plant = row["Plant"]
    equipment = row["Equipment"]

    total_hours += hours                 # Add to the week total
    hours_by_plant[plant] += hours       # Add to that plant's running tally
    hours_by_equipment[equipment] += hours  # Add to that equipment's running tally

# Sort rows by date for the daily log table (ISO dates like 2025-01-20 sort correctly as text)
rows_sorted = sorted(rows, key=lambda r: r["Date"])

# Find the week date range (first and last date in the data)
dates = [row["Date"] for row in rows]
week_start = min(dates)  # Earliest date
week_end   = max(dates)  # Latest date

# Format dates as "Jan 20, 2025" for display in the report header
def format_date(iso_str):
    """Convert '2025-01-20' to 'Jan 20, 2025'."""
    return datetime.strptime(iso_str, "%Y-%m-%d").strftime("%b %d, %Y")

date_range_text = f"{format_date(week_start)}  to  {format_date(week_end)}"


# ---------------------------------------------------------------------------
# STEP 3: BUILD THE PDF
# ---------------------------------------------------------------------------
# We create a class that inherits from FPDF. This lets us define a custom
# header and footer that appear on every page automatically.
# Think of it like a title block on a wiring diagram — defined once, repeated everywhere.

class WeeklyReport(FPDF):

    def header(self):
        """Printed at the top of every page."""
        self.set_font("Helvetica", style="B", size=18)
        self.set_text_color(30, 30, 30)
        self.cell(0, 10, "Weekly Maintenance Report", align="C", new_x="LMARGIN", new_y="NEXT")

        self.set_font("Helvetica", size=11)
        self.set_text_color(80, 80, 80)
        self.cell(0, 7, date_range_text, align="C", new_x="LMARGIN", new_y="NEXT")

        # Draw a horizontal line under the header
        self.set_draw_color(150, 150, 150)
        self.line(self.l_margin, self.get_y(), self.w - self.r_margin, self.get_y())
        self.ln(4)  # Small gap after the line

    def footer(self):
        """Printed at the bottom of every page."""
        self.set_y(-15)  # Position 15 mm from the bottom
        self.set_font("Helvetica", style="I", size=8)
        self.set_text_color(150, 150, 150)
        self.cell(0, 10, f"Page {self.page_no()}", align="C")


# ---------------------------------------------------------------------------
# Helper functions for drawing table rows
# ---------------------------------------------------------------------------

# Colour constants (RGB)
COLOUR_HEADER_BG  = (40,  80,  120)   # Dark blue — table header background
COLOUR_HEADER_TXT = (255, 255, 255)   # White text on header
COLOUR_ROW_ALT    = (235, 242, 250)   # Very light blue — alternating row shading
COLOUR_ROW_PLAIN  = (255, 255, 255)   # White — standard row


def draw_table_header(pdf, col_widths, col_labels):
    """Draw a single header row with dark blue background and white text."""
    pdf.set_fill_color(*COLOUR_HEADER_BG)
    pdf.set_text_color(*COLOUR_HEADER_TXT)
    pdf.set_font("Helvetica", style="B", size=10)
    for label, width in zip(col_labels, col_widths):
        pdf.cell(width, 8, label, border=0, fill=True, new_x="RIGHT", new_y="TOP")
    pdf.ln()  # Move down after the row


def draw_table_row(pdf, col_widths, col_values, row_index):
    """Draw a data row with alternating shading. row_index 0 = white, 1 = light blue."""
    if row_index % 2 == 0:
        pdf.set_fill_color(*COLOUR_ROW_PLAIN)
    else:
        pdf.set_fill_color(*COLOUR_ROW_ALT)
    pdf.set_text_color(30, 30, 30)
    pdf.set_font("Helvetica", size=9)
    for value, width in zip(col_values, col_widths):
        pdf.cell(width, 7, str(value), border=0, fill=True, new_x="RIGHT", new_y="TOP")
    pdf.ln()


# ---------------------------------------------------------------------------
# STEP 4: CREATE THE PDF DOCUMENT
# ---------------------------------------------------------------------------

pdf = WeeklyReport(orientation="P", unit="mm", format="A4")
pdf.set_margins(left=15, top=15, right=15)
pdf.set_auto_page_break(auto=True, margin=20)  # Auto add new page if content overflows
pdf.add_page()


# --- Section: Total Hours Summary box ---
# A shaded grey box showing the week total at a glance.

pdf.set_fill_color(230, 230, 230)        # Light grey background
pdf.set_text_color(30, 30, 30)
pdf.set_font("Helvetica", style="B", size=13)
pdf.cell(0, 12, f"Total Hours This Week:  {total_hours} hrs", align="C",
         fill=True, new_x="LMARGIN", new_y="NEXT")
pdf.ln(6)


# --- Section: Hours by Plant table ---

pdf.set_font("Helvetica", style="B", size=11)
pdf.set_text_color(30, 30, 30)
pdf.cell(0, 8, "Hours by Plant", new_x="LMARGIN", new_y="NEXT")
pdf.ln(1)

plant_col_widths = [120, 60]   # Column widths in mm
plant_col_labels = ["Plant", "Hours"]

draw_table_header(pdf, plant_col_widths, plant_col_labels)

# Sort plants alphabetically so the table is easy to scan
for i, (plant, hrs) in enumerate(sorted(hours_by_plant.items())):
    draw_table_row(pdf, plant_col_widths, [plant, hrs], i)

pdf.ln(6)


# --- Section: Hours by Equipment table ---

pdf.set_font("Helvetica", style="B", size=11)
pdf.set_text_color(30, 30, 30)
pdf.cell(0, 8, "Hours by Equipment", new_x="LMARGIN", new_y="NEXT")
pdf.ln(1)

equip_col_widths = [120, 60]
equip_col_labels = ["Equipment", "Hours"]

draw_table_header(pdf, equip_col_widths, equip_col_labels)

for i, (equip, hrs) in enumerate(sorted(hours_by_equipment.items())):
    draw_table_row(pdf, equip_col_widths, [equip, hrs], i)

pdf.ln(6)


# --- Section: Full Daily Log table ---
# All job entries sorted by date, showing the full details.

pdf.set_font("Helvetica", style="B", size=11)
pdf.set_text_color(30, 30, 30)
pdf.cell(0, 8, "Daily Log", new_x="LMARGIN", new_y="NEXT")
pdf.ln(1)

# Column widths must add up to the printable page width (A4 = 210mm, margins 15+15 = 30mm, so 180mm usable)
log_col_widths = [28, 30, 30, 72, 20]
log_col_labels = ["Date", "Plant", "Equipment", "Description", "Hrs"]

draw_table_header(pdf, log_col_widths, log_col_labels)

for i, row in enumerate(rows_sorted):
    # Format the date for display (e.g., "Jan 20")
    display_date = datetime.strptime(row["Date"], "%Y-%m-%d").strftime("%b %d")
    values = [
        display_date,
        row["Plant"],
        row["Equipment"],
        row["Description"],
        row["Hours"],
    ]
    draw_table_row(pdf, log_col_widths, values, i)


# ---------------------------------------------------------------------------
# STEP 5: SAVE THE PDF
# ---------------------------------------------------------------------------
# The filename includes today's date so each week creates a new file
# and old reports are never overwritten.

output_filename = f"weekly_report_{datetime.today().strftime('%Y-%m-%d')}.pdf"
pdf.output(output_filename)

print(f"Report saved: {output_filename}")
print(f"Week:         {date_range_text}")
print(f"Total hours:  {total_hours}")
print(f"Plants:       {dict(sorted(hours_by_plant.items()))}")
print(f"Equipment:    {dict(sorted(hours_by_equipment.items()))}")
