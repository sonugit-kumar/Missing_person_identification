import pyodbc

conn = pyodbc.connect(
    r'DRIVER={SQL Server};'
    r'SERVER=SONU\MSSQLSERVER01;'
    r'DATABASE=MissingPersonDB;'
    r'Trusted_Connection=yes;'
)

cursor = conn.cursor()

query = """
INSERT INTO missing_persons
(full_name, age, gender, missing_date, last_seen_location, contact_number, image_path)
VALUES (?, ?, ?, ?, ?, ?, ?)
"""

values = (
    "Rahul Kumar",
    18,
    "Male",
    "2026-05-20",
    "Delhi",
    "9876543210",
    "images/rahul.jpg"
)

cursor.execute(query, values)

conn.commit()

print("Data Inserted Successfully")