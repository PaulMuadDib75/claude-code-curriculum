# ============================================================
# database.py — SQLite Database Setup and Helper Functions
# ============================================================
# This file handles everything related to storing data.
# Think of it like the filing cabinet for our app.
# It creates the database, fills it with starting data,
# and provides functions to read and write records.
#
# SQLite is a lightweight database that stores everything in
# a single file (take5.db). No server needed — it's built into Python.

import sqlite3  # Built into Python — no install needed
import os

# --- DATABASE FILE LOCATION ---
# __file__ is the path to this script.
# os.path.dirname() gets the folder it lives in.
# This ensures take5.db is always created next to this file.
DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "take5.db")


# ============================================================
# FUNCTION: init_db
# Sets up the database on first run
# ============================================================
def init_db():
    """
    Sets up the database. Called once when the app starts.
    Creates the three tables if they don't already exist,
    then fills them with pre-loaded data if they're empty.

    Like commissioning a new panel — you only do the full setup once,
    but it's safe to call again without causing damage.
    """
    # Connect to the database file (creates it if it doesn't exist)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row  # Makes rows behave like dictionaries

    # --- CREATE TABLES ---
    # CREATE TABLE IF NOT EXISTS means: only create if it doesn't already exist.
    # So running init_db() multiple times is safe — nothing gets overwritten.
    conn.execute("""
        CREATE TABLE IF NOT EXISTS hazards (
            id        INTEGER PRIMARY KEY AUTOINCREMENT,
            name      TEXT NOT NULL,
            is_custom INTEGER DEFAULT 0
        )
    """)
    # is_custom: 0 = pre-loaded entry, 1 = added by user

    conn.execute("""
        CREATE TABLE IF NOT EXISTS risks (
            id        INTEGER PRIMARY KEY AUTOINCREMENT,
            name      TEXT NOT NULL,
            is_custom INTEGER DEFAULT 0
        )
    """)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS controls (
            id        INTEGER PRIMARY KEY AUTOINCREMENT,
            name      TEXT NOT NULL,
            is_custom INTEGER DEFAULT 0
        )
    """)

    conn.commit()

    # --- FILL WITH STARTING DATA ---
    seed_db(conn)

    conn.close()


# ============================================================
# FUNCTION: seed_db
# Inserts the pre-loaded hazards, risks, and controls
# ============================================================
def seed_db(conn):
    """
    Fills the database with the starting safety options.
    Only runs if the tables are empty — prevents duplicates on restart.

    Like labelling all the breakers in a new panel before energizing.
    You label them once; after that the labels stay.
    """

    # --- CHECK IF ALREADY SEEDED ---
    # COUNT(*) returns how many rows are in the table
    count = conn.execute("SELECT COUNT(*) FROM hazards").fetchone()[0]
    if count > 0:
        return  # Already has data — skip seeding

    # --- HAZARDS (8 pre-loaded) ---
    # Each tuple has one item: the hazard name (the comma makes it a tuple)
    hazards = [
        ("Vehicles/Mobile Equipment/Pedestrian Segregation",),
        ("Electrical/Energized Equipment/LOTOTO",),
        ("Mechanical/Stored Energy/Pressurized Systems",),
        ("Rotating Equipment",),
        ("Working at Heights",),
        ("Sharp Tools/Cutting Tools",),
        ("Overlapping Work Areas",),
        ("Working Alone",),
    ]
    # executemany runs the INSERT once for each item in the list
    conn.executemany("INSERT INTO hazards (name) VALUES (?)", hazards)

    # --- RISKS (22 pre-loaded) ---
    risks = [
        ("Electrical Shock",),
        ("Electrocution",),
        ("Arc Flash/Blast",),
        ("Crush injury",),
        ("Entanglement",),
        ("Stored energy release",),
        ("Fall from elevation",),
        ("Falling objects",),
        ("Impact injury",),
        ("Strike by vehicle",),
        ("Pedestrian collision",),
        ("Blind spot contact",),
        ("Lacerations",),
        ("Puncture wounds",),
        ("Eye injury",),
        ("Unplanned contact with other crews",),
        ("Communication failure",),
        ("Delayed emergency response",),
        ("No witness to incident",),
        ("Noise induced hearing loss",),
        ("Dust/fume inhalation",),
        ("Strain/sprain",),
    ]
    conn.executemany("INSERT INTO risks (name) VALUES (?)", risks)

    # --- CONTROLS (14 pre-loaded) ---
    controls = [
        ("LOTOTO applied and verified",),
        ("Test before you touch - voltage verified with meter",),
        ("Inspect meter leads before use",),
        ("Arc flash PPE worn (suit, face shield, gloves)",),
        ("Barricades and signage in place",),
        ("Spotter assigned",),
        ("Safety harness and lanyard attached to anchor point",),
        ("Buddy system in place - working alone permit completed",),
        ("Two-way communication established",),
        ("Tool inspection completed before use",),
        ("Cut resistant gloves worn",),
        ("Safety glasses/face shield worn",),
        ("Crew communication completed - overlapping work reviewed",),
        ("Hearing protection worn",),
    ]
    conn.executemany("INSERT INTO controls (name) VALUES (?)", controls)

    conn.commit()


# ============================================================
# FUNCTION: get_all
# Returns all rows from a given table as a list of dicts
# ============================================================
def get_all(table_name):
    """
    Fetches every row from the specified table.
    Returns a list of dictionaries like:
        [{"id": 1, "name": "...", "is_custom": 0}, ...]

    table_name must be: "hazards", "risks", or "controls"
    """
    # Only allow the three known table names — safety check
    allowed = ("hazards", "risks", "controls")
    if table_name not in allowed:
        return []

    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row  # Rows act like dicts

    rows = conn.execute(
        f"SELECT * FROM {table_name} ORDER BY id"
    ).fetchall()

    conn.close()

    # Convert sqlite3.Row objects to plain Python dicts
    return [dict(row) for row in rows]


# ============================================================
# FUNCTION: add_custom
# Saves a user-entered item to the database
# ============================================================
def add_custom(table_name, text):
    """
    Saves a custom hazard, risk, or control to the database.
    Checks for duplicates first — won't add the same thing twice.
    Returns the name string so it can be used in the PDF.

    Like labelling a new wire — you check if it's already labelled
    before adding a new tag.
    """
    allowed = ("hazards", "risks", "controls")
    if table_name not in allowed:
        return text  # Return the text unchanged if table name is wrong

    conn = sqlite3.connect(DB_PATH)

    # --- CHECK FOR DUPLICATE (case-insensitive) ---
    # LOWER() converts both sides to lowercase before comparing
    existing = conn.execute(
        f"SELECT id FROM {table_name} WHERE LOWER(name) = LOWER(?)",
        (text,)
    ).fetchone()

    if not existing:
        # Not a duplicate — insert it with is_custom=1 to mark it as user-added
        conn.execute(
            f"INSERT INTO {table_name} (name, is_custom) VALUES (?, 1)",
            (text,)
        )
        conn.commit()

    conn.close()
    return text  # Return the text so Flask can add it to the PDF list


# ============================================================
# STANDALONE TEST — run this file directly to verify setup:
#   python database.py
# ============================================================
if __name__ == "__main__":
    print("Setting up database...")
    init_db()
    print(f"Hazards loaded:  {len(get_all('hazards'))}")
    print(f"Risks loaded:    {len(get_all('risks'))}")
    print(f"Controls loaded: {len(get_all('controls'))}")
    print(f"Database file:   {DB_PATH}")
    print("All good!")
