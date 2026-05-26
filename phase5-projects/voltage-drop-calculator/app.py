# app.py — Flask Web Application
#
# This is the "switchboard" of the app. It:
#   1. Receives the user's form inputs from the browser (POST request)
#   2. Validates those inputs
#   3. Sends them to calculations.py for the actual math
#   4. Sends the results back to the browser via the HTML template
#
# Flask works like this: the browser asks for a page (GET),
# Flask sends the form. The user fills it out and clicks submit (POST),
# Flask reads the values, does the work, and sends back the results.

from flask import Flask, render_template, request
from calculations import calculate_voltage_drop
from data.cec_tables import CONDUCTOR_SIZES_ORDERED

# Create the Flask application object.
# __name__ tells Flask where to look for templates and static files.
app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def index():
    """
    The single route for this app — handles both GET and POST at the root URL.

    GET:  User opens the page → show the blank form
    POST: User submits the form → calculate and show results
    """

    # Start with no result and no error
    result = None
    error = None
    form_data = {}  # stores what the user typed, so we can refill the form on errors

    if request.method == "POST":
        # --- Read all form fields ---
        # request.form is a dictionary of everything the user submitted.
        # .get() returns None (not a crash) if a field is missing.
        phase          = request.form.get("phase", "").strip()
        material       = request.form.get("material", "").strip()
        conductor_size = request.form.get("conductor_size", "").strip()

        # These three come in as strings — we'll convert to float after validation
        system_voltage_str = request.form.get("system_voltage", "").strip()
        length_m_str       = request.form.get("length_m", "").strip()
        load_amps_str      = request.form.get("load_amps", "").strip()

        # Save what was submitted so the form stays filled in after an error
        form_data = {
            "phase":          phase,
            "material":       material,
            "conductor_size": conductor_size,
            "system_voltage": system_voltage_str,
            "length_m":       length_m_str,
            "load_amps":      load_amps_str,
        }

        # --- Validate inputs ---
        # Check that all fields were filled in and make sense
        try:
            system_voltage = float(system_voltage_str)
            length_m       = float(length_m_str)
            load_amps      = float(load_amps_str)

            if system_voltage <= 0:
                raise ValueError("System voltage must be greater than zero.")
            if length_m <= 0:
                raise ValueError("Run length must be greater than zero.")
            if load_amps <= 0:
                raise ValueError("Load current must be greater than zero.")
            if phase not in ("single", "three"):
                raise ValueError("Please select a valid phase type.")
            if material not in ("copper", "aluminum"):
                raise ValueError("Please select a valid conductor material.")
            if conductor_size not in CONDUCTOR_SIZES_ORDERED:
                raise ValueError("Please select a valid conductor size.")

        except ValueError as e:
            # Something was wrong — store the message and skip the calculation
            error = str(e)

        # --- Run the calculation (only if validation passed) ---
        if error is None:
            result = calculate_voltage_drop(
                phase=phase,
                system_voltage=system_voltage,
                material=material,
                conductor_size=conductor_size,
                length_m=length_m,
                load_amps=load_amps,
            )

    # Render the template — Flask fills in the blanks in index.html
    # and sends the completed HTML to the browser.
    return render_template(
        "index.html",
        conductor_sizes=CONDUCTOR_SIZES_ORDERED,
        form_data=form_data,
        result=result,
        error=error,
    )


# This block runs only when you execute "python app.py" directly.
# debug=True means Flask will show helpful error messages in the browser
# and automatically restart when you save changes to the code.
if __name__ == "__main__":
    app.run(debug=True)
