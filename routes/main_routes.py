from flask import Blueprint, render_template, request, redirect, url_for
import sqlite3
from datetime import datetime

main = Blueprint("main", __name__)

# ------------------ DATABASE INITIALIZATION ------------------
def init_db():
    conn = sqlite3.connect("waste.db")
    c = conn.cursor()

    c.execute("""
        CREATE TABLE IF NOT EXISTS bins (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            location TEXT,
            level INTEGER,
            status TEXT,
            last_updated TEXT
        )
    """)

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
    conn.close()

# Initialize DB once
init_db()


# ------------------ HOME ------------------
@main.route("/")
def home():
    return render_template("index.html")


# ------------------ PREDICT PAGE ------------------
@main.route("/predict_page")
def predict_page():
    return render_template("predict.html")


# ------------------ PREDICT BIN LEVEL ------------------
@main.route("/predict", methods=["POST"])
def predict():
    level = int(request.form["level"])
    location = "Area A"

    # Decision logic
    if level < 50:
        status = "Normal"
        color = "green"
        message = "Bin is in good condition."
    elif level < 80:
        status = "Almost Full"
        color = "orange"
        message = "Bin will require pickup soon."
    else:
        status = "Pickup Required"
        color = "red"
        message = "Immediate pickup required!"

    conn = sqlite3.connect("waste.db")
    c = conn.cursor()

    c.execute("""
        INSERT INTO bins (location, level, status, last_updated)
        VALUES (?, ?, ?, ?)
    """, (
        location,
        level,
        status,
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))

    conn.commit()
    conn.close()

    return render_template(
        "result.html",
        level=level,
        status=status,
        color=color,
        message=message
    )


# ------------------ ADMIN DASHBOARD ------------------
@main.route("/admin")
def admin():
    conn = sqlite3.connect("waste.db")
    c = conn.cursor()
    c.execute("SELECT * FROM bins")
    bins = c.fetchall()
    conn.close()

    return render_template("admin.html", bins=bins)


# ------------------ GENERATE ROUTE ------------------
@main.route("/route")
def generate_route():
    conn = sqlite3.connect("waste.db")
    c = conn.cursor()

    c.execute("SELECT * FROM bins")
    bins = c.fetchall()

    c.execute("SELECT location FROM bins WHERE level >= 80")
    pickup_bins = c.fetchall()

    conn.close()

    route = " → ".join([b[0] for b in pickup_bins]) if pickup_bins else "No bins require pickup"

    return render_template("admin.html", bins=bins, route=route)


# ------------------ CITIZEN PAGE ------------------
@main.route("/citizen")
def citizen():
    return render_template("citizen.html")


# ------------------ COMPLAINT ------------------
@main.route("/complaint", methods=["GET", "POST"])
def complaint():
    if request.method == "POST":
        name = request.form["name"]
        location = request.form["location"]
        text = request.form["complaint"]

        conn = sqlite3.connect("waste.db")
        c = conn.cursor()

        c.execute("""
            INSERT INTO complaints (name, location, complaint, status)
            VALUES (?, ?, ?, ?)
        """, (name, location, text, "Pending"))

        conn.commit()
        conn.close()

        return redirect(url_for("main.citizen"))

    return render_template("complaint.html")