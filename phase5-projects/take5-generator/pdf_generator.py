# ============================================================
# pdf_generator.py — PDF Creation Using fpdf2
# ============================================================
# This file creates the TAKE 5 PDF when the form is submitted.
#
# fpdf2 is a library that lets Python draw text, lines, and boxes
# on a PDF page — like laying out a paper form programmatically.
#
# Think of it like programming a plotter:
#   - You tell it where to move (set_xy)
#   - You tell it what to draw (cell, multi_cell, line)
#   - At the end, you save the result to a file (output)

from fpdf import FPDF
from datetime import datetime
import os


# ============================================================
# FUNCTION: generate_pdf
# Builds and saves the TAKE 5 PDF
# ============================================================
def generate_pdf(worker_name, date, time_str, task_description,
                 hazards, risks, controls):
    """
    Creates the TAKE 5 PDF with:
      - Header: title, worker name, date, time
      - Task description (the T column)
      - Three selection columns: A (hazards), K (risks), E (controls)

    Returns the filename string (e.g. 'TAKE5_2026-05-27_083045.pdf')
    so Flask knows what to offer for download.
    """

    # --- MAKE SURE THE pdfs/ FOLDER EXISTS ---
    # exist_ok=True means it won't crash if the folder is already there
    os.makedirs("pdfs", exist_ok=True)

    # --- BUILD THE FILENAME ---
    # Include seconds (%S) to prevent filename collisions if two PDFs
    # are generated within the same minute
    now = datetime.now()
    filename = f"TAKE5_{now.strftime('%Y-%m-%d_%H%M%S')}.pdf"
    filepath = os.path.join("pdfs", filename)

    # --- HANDLE EMPTY SELECTIONS ---
    # If nothing was checked for a column, show a placeholder
    # so the column isn't just blank in the PDF
    if not hazards:
        hazards = ["(none selected)"]
    if not risks:
        risks = ["(none selected)"]
    if not controls:
        controls = ["(none selected)"]
    if not task_description or not task_description.strip():
        task_description = "(not specified)"

    # --- CREATE THE PDF OBJECT ---
    # orientation="L" = Landscape (wide side horizontal)
    # Landscape A4 gives us 297mm of width — better for a 4-column layout
    # than portrait (210mm). Like laying the paper sideways.
    pdf = FPDF(orientation="L", unit="mm", format="A4")
    pdf.add_page()
    pdf.set_auto_page_break(auto=True, margin=15)

    # --- CALCULATE USABLE PAGE WIDTH ---
    # pdf.w = total page width (297mm landscape)
    # We subtract left and right margins to get the printable area
    usable_width = pdf.w - pdf.l_margin - pdf.r_margin

    # ============================================================
    # HEADER SECTION (full page width)
    # ============================================================

    # --- MAIN TITLE ---
    pdf.set_font("Helvetica", "B", 16)
    pdf.cell(
        usable_width, 10,
        "TAKE 5 - Field Level Hazard Assessment",
        border=0, align="C", new_x="LMARGIN", new_y="NEXT"
    )

    # --- WORKER / DATE / TIME INFO LINE ---
    pdf.set_font("Helvetica", "", 10)
    info_line = f"Worker: {worker_name}          Date: {date}          Time: {time_str}"
    pdf.cell(
        usable_width, 7,
        info_line,
        border=0, align="C", new_x="LMARGIN", new_y="NEXT"
    )

    # --- HORIZONTAL RULE ---
    # Draw a line across the page to separate the header from the body
    line_y = pdf.get_y() + 1
    pdf.line(pdf.l_margin, line_y, pdf.w - pdf.r_margin, line_y)
    pdf.ln(4)  # Move down 4mm below the line

    # ============================================================
    # FOUR-COLUMN BODY SECTION
    # ============================================================

    # Each column gets one quarter of the usable page width
    col_width = usable_width / 4

    # Record the Y position where all four column headers will start
    # All columns must begin at the same height on the page
    column_start_y = pdf.get_y()

    # --- DEFINE THE FOUR COLUMNS ---
    # Each column has:
    #   letter    — the big single letter (T, A, K, E)
    #   title     — the full description under the letter
    #   items     — the list of text items to print in that column
    columns = [
        {
            "letter": "T",
            "title": "Think Through\nthe Task",
            "items": [task_description]
        },
        {
            "letter": "A",
            "title": "Assess / Identify\nHazards",
            "items": hazards
        },
        {
            "letter": "K",
            "title": "Know\nthe Risk",
            "items": risks
        },
        {
            "letter": "E",
            "title": "Eliminate /\nControl",
            "items": controls
        },
    ]

    # We'll track where each column ends so we can draw
    # the bottom border at the same level across all columns
    column_bottom_ys = []

    # --- DRAW EACH COLUMN ---
    for i, col in enumerate(columns):

        # Calculate the X position of this column's left edge
        # Column 0 starts at the left margin
        # Column 1 starts one col_width in, etc.
        x = pdf.l_margin + (i * col_width)

        # --- LETTER HEADER (large, bold, centred) ---
        pdf.set_xy(x, column_start_y)
        pdf.set_font("Helvetica", "B", 22)
        pdf.cell(
            col_width, 12, col["letter"],
            border="LTR", align="C",
            new_x="RIGHT", new_y="TOP"
        )

        # --- COLUMN TITLE (smaller, wraps if needed) ---
        # set_xy positions us right below the letter header
        y_after_letter = column_start_y + 12
        pdf.set_xy(x, y_after_letter)
        pdf.set_font("Helvetica", "B", 8)
        pdf.multi_cell(
            col_width, 4, col["title"],
            border="LR", align="C"
        )
        # multi_cell moves the Y cursor down but resets X to left margin
        # We record Y here — items will start from this position

        # --- COLUMN ITEMS ---
        # Print each item with a dash prefix, one per row
        pdf.set_font("Helvetica", "", 9)
        for item in col["items"]:
            # Always reset X to this column before writing
            # (multi_cell keeps resetting X to the page left margin)
            current_y = pdf.get_y()
            pdf.set_xy(x, current_y)
            pdf.multi_cell(col_width, 5, f"- {item}", border="LR")

        # Record the bottom Y of this column
        column_bottom_ys.append(pdf.get_y())

    # --- DRAW BOTTOM BORDER ACROSS ALL COLUMNS ---
    # Find the deepest point among all four columns
    # (The tallest column sets the floor for the others)
    max_bottom_y = max(column_bottom_ys)

    # Draw a closing bottom-border cell for each column at that level
    for i in range(4):
        x = pdf.l_margin + (i * col_width)
        pdf.set_xy(x, max_bottom_y)
        # border="LTB" draws left, top (acts as bottom of last cell), and bottom
        pdf.cell(col_width, 0, "", border="LTB")

    # --- SAVE THE PDF TO FILE ---
    pdf.output(filepath)

    # Return just the filename (not the full path)
    # Flask will look for it inside the pdfs/ folder
    return filename


# ============================================================
# STANDALONE TEST — run this file directly to check PDF output:
#   python pdf_generator.py
#
# Open pdfs/TAKE5_...pdf to inspect the layout before running Flask.
# ============================================================
if __name__ == "__main__":
    test_file = generate_pdf(
        worker_name="John Smith",
        date="2026-05-27",
        time_str="08:30",
        task_description=(
            "Replace failed contactor in MCC bucket 4. "
            "Isolate feeder breaker, verify de-energized with meter, "
            "swap contactor, torque connections, re-energize."
        ),
        hazards=[
            "Electrical/Energized Equipment/LOTOTO",
            "Working Alone",
        ],
        risks=[
            "Electrical Shock",
            "Arc Flash/Blast",
            "Delayed emergency response",
        ],
        controls=[
            "LOTOTO applied and verified",
            "Test before you touch - voltage verified with meter",
            "Arc flash PPE worn (suit, face shield, gloves)",
            "Buddy system in place - working alone permit completed",
        ]
    )
    print(f"Test PDF created: pdfs/{test_file}")
    print("Open it to check the layout looks correct.")
