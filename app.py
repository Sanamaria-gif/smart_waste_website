from flask import Flask, render_template, request, redirect, url_for
import sqlite3
from datetime import datetime
import os

app = Flask(__name__)

# ------------------ DATABASE PATH ------------------
DB_PATH = os.path.join(os.path.dirname(__file__), "waste.db")

# ------------------ DATABASE INIT ------------------
def init_db():
    with sqlite3.connect(DB_PATH, check_same_thread=False, timeout=10) as conn:
        c = conn.cursor()

        # Create bins table if not exists (without last_updated initially)
        c.execute("""
            CREATE TABLE IF NOT EXISTS bins (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                location TEXT,
                level REAL,
                status TEXT
            )
        """)

        # Add last_updated column if missing
        try:
            c.execute("ALTER TABLE bins ADD COLUMN last_updated TEXT")
        except sqlite3.OperationalError:
            # Column already exists
            pass

        # Create complaints table if not exists
        c.execute("""
            CREATE TABLE IF NOT EXISTS complaints (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT,
                location TEXT,
                complaint TEXT,
                status TEXT
            )
        """)

        conn.commit()

# Initialize DB
init_db()

# ------------------ HOME ------------------
@app.route('/')
def home():
    return render_template("index.html")

# ------------------ PREDICT PAGE ------------------
@app.route('/predict_page')
def predict_page():
    # Provide location options to the template
    locations = ["Area A", "Area B", "Area C", "Area D"]
    return render_template("predict.html", locations=locations)

# ------------------ PREDICT ------------------
@app.route('/predict', methods=['POST'])
def predict():
    level_input = request.form.get('level', '').strip()
    location = request.form.get('location', 'Area A')  # dynamic location from form

    try:
        level = float(level_input)

        if level < 0 or level > 100:
            status = "Invalid Input"
            color = "black"
            message = "Please enter a value between 0 and 100."

        elif level < 30:
            status = "Bin is Empty"
            color = "green"
            message = "No immediate action required."

        elif 30 <= level <= 80:
            status = "Bin is Half Filled"
            color = "orange"
            message = "Monitor bin. Collection may be needed soon."

        else:
            status = "Bin is Full"
            color = "red"
            message = "Immediate collection required!"

        # Save to DB
        with sqlite3.connect(DB_PATH, check_same_thread=False, timeout=10) as conn:
            c = conn.cursor()
            c.execute("""
                INSERT INTO bins (location, level, status, last_updated)
                VALUES (?, ?, ?, ?)
            """, (location, level, status, datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
            conn.commit()

        return render_template("result.html", level=level, status=status, color=color, message=message, location=location)

    except ValueError:
        status = "Invalid Input"
        color = "black"
        message = "Please enter a numeric value between 0 and 100."
        return render_template("result.html", level=level_input, status=status, color=color, message=message, location=location)

# ------------------ ADMIN DASHBOARD ------------------
@app.route('/admin')
def admin():
    with sqlite3.connect(DB_PATH, check_same_thread=False, timeout=10) as conn:
        c = conn.cursor()
        c.execute("SELECT * FROM bins")
        bins = c.fetchall()
    return render_template("admin.html", bins=bins)

# ------------------ ROUTE GENERATION ------------------
@app.route('/route')
def generate_route():
    with sqlite3.connect(DB_PATH, check_same_thread=False, timeout=10) as conn:
        c = conn.cursor()
        c.execute("SELECT * FROM bins")
        bins = c.fetchall()
        c.execute("SELECT location FROM bins WHERE level >= 80")
        pickup_bins = c.fetchall()

    route = " → ".join([b[0] for b in pickup_bins]) if pickup_bins else "No bins require pickup"
    return render_template("admin.html", bins=bins, route=route)

# ------------------ CITIZEN PAGE ------------------
@app.route('/citizen')
def citizen():
    return render_template("citizen.html")

# ------------------ COMPLAINT ------------------
@app.route('/complaint', methods=['GET', 'POST'])
def complaint():
    if request.method == 'POST':
        name = request.form['name'].strip()
        location = request.form['location'].strip()
        text = request.form['complaint'].strip()

        with sqlite3.connect(DB_PATH, check_same_thread=False, timeout=10) as conn:
            c = conn.cursor()
            c.execute("""
                INSERT INTO complaints (name, location, complaint, status)
                VALUES (?, ?, ?, ?)
            """, (name, location, text, "Pending"))
            conn.commit()

        return redirect(url_for('citizen'))

    return render_template("complaint.html")

# ------------------ RUN APP ------------------
if __name__ == '__main__':
    app.run(debug=True, use_reloader=False)