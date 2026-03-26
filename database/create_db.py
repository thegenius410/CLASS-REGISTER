import sqlite3

# Connect to database (creates it if doesn't exist)
conn = sqlite3.connect('attendance.db')
cursor = conn.cursor()

# Read and run schema.sql
with open('schema.sql', 'r') as f:
    cursor.executescript(f.read())
    print("✅ Tables created")

# Read and run seed.sql
with open('seed.sql', 'r') as f:
    cursor.executescript(f.read())
    print("✅ Sample data added")

# Save and close
conn.commit()
conn.close()

print("✅ Database created successfully!")