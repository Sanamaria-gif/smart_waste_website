import sqlite3

# Connect to SQLite database
conn = sqlite3.connect('waste.db', check_same_thread=False)
cursor = conn.cursor()

# Users Table (Optional for login)
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    role TEXT CHECK(role IN ('admin','citizen')) NOT NULL
)
""")

# Bins Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS bins (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    location TEXT NOT NULL,
    percentage INTEGER DEFAULT 0,
    status TEXT DEFAULT 'Empty',
    last_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

# Complaints Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS complaints (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    bin_id INTEGER,
    message TEXT NOT NULL,
    status TEXT DEFAULT 'Pending',
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY(user_id) REFERENCES users(id),
    FOREIGN KEY(bin_id) REFERENCES bins(id)
)
""")

# Routes Table for Scheduler
cursor.execute("""
CREATE TABLE IF NOT EXISTS routes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    bin_id INTEGER,
    truck_id TEXT,
    scheduled_time TIMESTAMP,
    completed INTEGER DEFAULT 0,
    FOREIGN KEY(bin_id) REFERENCES bins(id)
)
""")

conn.commit()
print("Database setup complete!")

