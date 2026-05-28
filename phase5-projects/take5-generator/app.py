# ============================================================
# app.py — Main Flask Application
# ============================================================
# This file starts the web server and handles all the routes.
#
# A "route" is a URL path the server listens to.
# When someone visits a URL, Flask runs the matching function.
#
# Think of routes like a panel directory:
#   /             = home page (the TAKE 5 form)
#   /submit       = where the completed form gets sent
#   /confirmation = the "success" page after the PDF is made
#   /download/... = serves the PDF file for download

from flask import (
    Flask,
    render_template,    # renders an HTML template file
    request,            # lets us read form data sent from the browser
    redirect,           # sends the browser to a different URL
    url_for,            # builds URLs from route function names
    send_from_directory # safely serves a file from a folder
)
from datetime import datetime
import database        # our database helper (database.py)
import pdf_generator   # our PDF creation helper (pdf_generator.py)

# --- CREATE THE FLASK APP ---
# Flask(__name__) creates the web server.
# __name__ tells Flask where to find templates and static files.
app = Flask(__name__)


# ============================================================
# ROUTE: GET /
# Shows the TAKE 5 form
# ============================================================
@app.route("/")
def index():
    """
    The home page — displays the TAKE 5 fill-out form.
    Loads all hazards, risks, and controls from the database
    so the checkbox lists are always current (including custom entries).
    Also auto-fills today's date and the current time.
    """
    # Load all options from the database
    hazards  = database.get_all("hazards")
    risks    = database.get_all("risks")
    controls = database.get_all("controls")

    # Get today's date in YYYY-MM-DD format (matches HTML date input)
    today = datetime.now().strftime("%Y-%m-%d")

    # Get current time in HH:MM format (matches HTML time input)
    now = datetime.now().strftime("%H:%M")

    # Render the form template and pass all the data into it
    # The template uses {{ hazards }}, {{ today }}, etc. to fill in the values
    return render_template(
        "index.html",
        hazards=hazards,
        risks=risks,
        controls=controls,
        today=today,
        now=now,
        error=None  # No error message on first load
    )


# ============================================================
# ROUTE: POST /submit
# Processes the form submission and generates the PDF
# ============================================================
@app.route("/submit", methods=["POST"])
def submit():
    """
    Handles the form data when the worker taps 'Generate PDF'.
    Steps:
      1. Read all fields from the submitted form
      2. Validate that worker name was filled in
      3. Save any custom entries to the database
      4. Call the PDF generator
      5. Redirect to the confirmation page
    """

    # --- READ FORM FIELDS ---
    # request.form is a dictionary of everything the browser sent
    # .get("field_name", "") returns "" if the field was missing
    # .strip() removes accidental leading/trailing spaces
    worker_name      = request.form.get("worker_name", "").strip()
    date             = request.form.get("date", "").strip()
    time_str         = request.form.get("time", "").strip()
    task_description = request.form.get("task_description", "").strip()

    # .getlist() returns a Python list of all checked checkboxes with that name
    # If nothing was checked, it returns an empty list []
    hazards  = request.form.getlist("hazards")
    risks    = request.form.getlist("risks")
    controls = request.form.getlist("controls")

    # Custom text fields — the worker can type in something not on the list
    custom_hazard  = request.form.get("custom_hazard", "").strip()
    custom_risk    = request.form.get("custom_risk", "").strip()
    custom_control = request.form.get("custom_control", "").strip()

    # --- VALIDATE WORKER NAME ---
    # Worker name is the only required field.
    # If it's blank, re-show the form with an error message.
    if not worker_name:
        hazards_list  = database.get_all("hazards")
        risks_list    = database.get_all("risks")
        controls_list = database.get_all("controls")
        today = datetime.now().strftime("%Y-%m-%d")
        now   = datetime.now().strftime("%H:%M")
        return render_template(
            "index.html",
            hazards=hazards_list,
            risks=risks_list,
            controls=controls_list,
            today=today,
            now=now,
            error="Worker name is required before generating the PDF."
        )

    # --- SAVE CUSTOM ENTRIES AND ADD THEM TO THE SELECTION LISTS ---
    # If the worker typed a custom hazard, save it to the database
    # and add it to the hazards list so it appears in the PDF
    if custom_hazard:
        name = database.add_custom("hazards", custom_hazard)
        hazards.append(name)

    if custom_risk:
        name = database.add_custom("risks", custom_risk)
        risks.append(name)

    if custom_control:
        name = database.add_custom("controls", custom_control)
        controls.append(name)

    # --- GENERATE THE PDF ---
    # This calls pdf_generator.py and gets back the filename
    filename = pdf_generator.generate_pdf(
        worker_name=worker_name,
        date=date,
        time_str=time_str,
        task_description=task_description,
        hazards=hazards,
        risks=risks,
        controls=controls
    )

    # --- REDIRECT TO CONFIRMATION PAGE ---
    # We pass the filename in the URL so the confirmation page
    # can show it and build the download link
    return redirect(url_for("confirmation", file=filename))


# ============================================================
# ROUTE: GET /confirmation
# Shows the success page with download button
# ============================================================
@app.route("/confirmation")
def confirmation():
    """
    Shown after the PDF is successfully generated.
    Displays the filename and a button to download the PDF.
    """
    filename = request.args.get("file", "")
    return render_template("confirmation.html", filename=filename)


# ============================================================
# ROUTE: GET /download/<filename>
# Serves the PDF file to the browser
# ============================================================
@app.route("/download/<filename>")
def download(filename):
    """
    Sends the generated PDF to the browser as a file download.
    send_from_directory() is the safe way to serve files —
    it only looks inside the pdfs/ folder, not the whole computer.
    as_attachment=True tells the browser to download it, not display it.
    """
    return send_from_directory("pdfs", filename, as_attachment=True)


# ============================================================
# START THE SERVER
# ============================================================
if __name__ == "__main__":
    # Initialise the database (creates tables and seeds data if needed)
    database.init_db()

    # Start the web server
    # host="0.0.0.0" listens on all network interfaces —
    #   this is what makes it reachable from your phone on the same WiFi
    # port=5000 — visit http://<your-computer-ip>:5000 from your phone
    # debug=True — shows errors in the browser during development
    print("Starting TAKE 5 Generator...")
    print("Open in browser: http://localhost:5000")
    print("On your phone (same WiFi): http://<your-IP>:5000")
    app.run(host="0.0.0.0", port=5000, debug=True)
