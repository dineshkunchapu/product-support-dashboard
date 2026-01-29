import sqlite3

conn = sqlite3.connect("database.db")
cur = conn.cursor()

cur.execute("""
CREATE TABLE tickets (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    category TEXT NOT NULL,
    priority TEXT NOT NULL,
    status TEXT NOT NULL,
    created_date TEXT NOT NULL,
    resolution_time INTEGER NOT NULL
)
""")

cur.executemany("""
INSERT INTO tickets (category, priority, status, created_date, resolution_time)
VALUES (?, ?, ?, ?, ?)
""", [
    ("Ads Performance", "High", "Open", "2025-01-10", 0),
    ("Billing Issue", "Medium", "Resolved", "2025-01-08", 48),
    ("Account Access", "High", "In Progress", "2025-01-09", 24),
    ("Reporting Bug", "Low", "Resolved", "2025-01-07", 72)
])

conn.commit()
conn.close()

print("Database created successfully")
