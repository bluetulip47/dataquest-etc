import sqlite3
import sys

###
### Script to fetch n sites visited in Safari after given date and time
###

if len(sys.argv) < 4:
    print("Usage: python3 safarihistory.py <date> <time> <num>")
    sys.exit(1)

conn = sqlite3.connect("/Users/katrinahayes/Library/Safari/History.db")

cur = conn.cursor()

date = sys.argv[1]
time = sys.argv[2]
num = sys.argv[3]

query = """
    SELECT 
        datetime(visit_time + 978307200, 'unixepoch', 'localtime') AS visit_date,
        title
    FROM history_visits
    WHERE visit_date >= ?
    ORDER BY visit_time ASC
    LIMIT ?;
    """

cur.execute(query, (date + " " +  time, num))

for visit_date, title in cur.fetchall():
    print(visit_date + " " + str(title))
