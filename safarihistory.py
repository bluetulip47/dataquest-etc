import sqlite3
import sys

if len(sys.argv) < 3:
    print("Usage: python3 safarihistory.py <date> <time>")
    sys.exit(1)

conn = sqlite3.connect("/Users/katrinahayes/Library/Safari/History.db")

cur = conn.cursor()

date = sys.argv[1]
time = sys.argv[2]

query = """
    SELECT 
        datetime(visit_time + 978307200, 'unixepoch', 'localtime') AS visit_date,
        title
    FROM history_visits
    WHERE visit_date >= ?
    ORDER BY visit_time ASC
    LIMIT 20;
    """

cur.execute(query, ("2026-12-28 00:00:00",))

for visit_date, title in cur.fetchall():
    print(visit_date + " " + title)
