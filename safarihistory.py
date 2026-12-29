import sqlite3
import sys
from pathlib import Path

###
### Script to fetch n sites visited in Safari after given date and time
###
### Please note: this is intended to be run from the command line in the terminal.
###    In order for it to work, you must grant Full Disk Access to Terminal.app
###    in System Settings > Privacy & Security > Full Disk Access. As such, I
###    recommend that you only run this script if you understand the whole thing;
###    also, be sure to turn the setting off as soon as you're done using the script.
###

if len(sys.argv) < 4:
    print("Usage: python3 safarihistory.py <date> <time> <num>")
    # Example: python3 safarihistory.py 2026-12-05 14:00:00 10
    sys.exit(1)

conn = sqlite3.connect("file:" + str(Path.home()) + "/Library/Safari/History.db?mode=ro", uri=True)

cur = conn.cursor()

date = sys.argv[1]
time = sys.argv[2]
num = sys.argv[3]

query = """
    SELECT datetime(a.visit_time + 978307200, 'unixepoch', 'localtime') AS visit_date, a.title, b.url
    FROM history_visits a, history_items b
    WHERE a.history_item = b.id AND visit_date >= ?
    ORDER BY visit_time ASC
    LIMIT ?;
    """

cur.execute(query, (date + " " +  time, num))

print()

for visit_date, title, url in cur.fetchall():
    print(visit_date + " " + str(title) + "\n" + url + "\n")
