import requests
import sqlite3

url = "https://openlibrary.org/search.json?q=hacker&limit=20"
response = requests.get(url, timeout=60)
data = response.json()

rows= []
for b in data["docs"]:
    title = b.get("title")
    authors = b.get("author_name",[])
    author = ", ".join(authors)
    year = b.get("first_publish_year")
    rows.append([title, author, year])

for row in rows:
    print(row)

conn = sqlite3.connect("books.db")
cur = conn.cursor()

# create table if not exists sqlite part
cur.execute("""
CREATE TABLE IF NOT EXISTS books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    author TEXT,
    year INTEGER,
    UNIQUE(title, author)
)
""")

conn.commit()
print("Table is ready")

# save data to database
cur.executemany(
    "INSERT OR IGNORE INTO books (title, author, year) VALUES (?, ?, ?)",
    rows
)
conn.commit()
print("Books saved:", cur.rowcount)


# read data back from database
cur.execute("SELECT title, author, year FROM books ORDER BY title")
books = cur.fetchall()

print("\nBooks in database:", len(books))
print("-" * 60)

for title, author, year in books:
    print(f"{title} | {author or 'Unknown'} | {year or 'N/A'}")

conn.close()