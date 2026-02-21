import sqlite3
import random
import os

# Path to your database
DB_PATH = os.path.join(os.path.dirname(__file__), "waste.db")

# List of locations to assign
locations = ["Area A", "Area B", "Area C", "Area D"]

# Connect to the database
with sqlite3.connect(DB_PATH) as conn:
    c = conn.cursor()

    # Fetch all bin IDs
    c.execute("SELECT id FROM bins")
    rows = c.fetchall()

    # Update each bin with a random location
    for row in rows:
        bin_id = row[0]
        loc = random.choice(locations)
        c.execute("UPDATE bins SET location = ? WHERE id = ?", (loc, bin_id))

    conn.commit()

print(f"Updated {len(rows)} bins with random locations successfully.")