import sqlite3

# Connect to database
conn = sqlite3.connect("hospital.db")

# Create cursor
cursor = conn.cursor()

# Create Patient Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS patient(
    patient_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    age INTEGER,
    gender TEXT,
    phone TEXT,
    address TEXT,
    disease TEXT
)
""")

conn.commit()
conn.close()

print("Database and Patient table created successfully.")
