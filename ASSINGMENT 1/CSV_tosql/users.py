import csv
import re
from pathlib import Path
import sqlite3

with open("users.csv", newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    rows = []
    for row in reader:
        rows.append(row)

print("Rows read:", len(rows))
print(rows[0])

EMAIL_PATTERN = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")

clean_rows = []
seen_emails = set()
skipped = 0

for row in rows:
    name = (row.get("name") or "").strip()
    email = (row.get("email") or "").strip().lower()

    if not name or not EMAIL_PATTERN.match(email):
        skipped += 1
        continue

    if email in seen_emails:
        skipped += 1
        continue

    seen_emails.add(email)
    clean_rows.append((name, email))

print("Rows read:", len(rows))
print("Clean rows:", len(clean_rows))
print("Skipped rows:", skipped)
print(clean_rows[:3])

DB_FILE = Path(__file__).parent / "users.db"

conn = sqlite3.connect(DB_FILE)

conn.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT NOT NULL UNIQUE
    )
""")

cur = conn.executemany(
    "INSERT OR IGNORE INTO users (name, email) VALUES (?, ?)",
    clean_rows
)
conn.commit()
print("New users saved:", cur.rowcount)

print("\nUsers in database:")
print("-" * 40)
for user_id, name, email in conn.execute("SELECT id, name, email FROM users"):
    print(user_id, "|", name, "|", email)

conn.close()