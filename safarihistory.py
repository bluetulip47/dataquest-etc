import sqlite3
import sys
from pathlib import Path
from datetime import datetime

###
### Script to fetch n sites visited in Safari after given date and time
###
### Please note: this is intended to be run from the command line in the terminal.
###    In order for it to work, you must grant Full Disk Access to Terminal.app
###    in System Settings > Privacy & Security > Full Disk Access. As such, I
###    recommend that you only run this script if you understand the whole thing;
###    also, be sure to turn the setting off as soon as you're done using the script.
###

if len(sys.argv) != 4:
    print("Usage: python3 safarihistory.py <date> <time> <num>")
    # Example: python3 safarihistory.py 2026-12-05 14:00:00 10
    sys.exit(1)

arg_date = sys.argv[1]
arg_time = sys.argv[2]

try:
    date_time = datetime.strptime(f"{arg_date} {arg_time}", "%Y-%m-%d %H:%M:%S")
    arg_num = int(sys.argv[3])
    if arg_num < 1:
        sys.exit("Num must be greater than 0")
except ValueError:
    sys.exit("Date must be YYYY-MM-DD, time HH:MM:SS, and num a whole number")

try:
    conn = sqlite3.connect("file:" + str(Path.home()) + "/Library/Safari/History.db?mode=ro", uri=True)
except sqlite3.OperationalError:
    sys.exit("\nDatabase connection failed\nCheck that your Terminal has Full Disk Access\n")

cur = conn.cursor()

query = """
    SELECT datetime(a.visit_time + 978307200, 'unixepoch', 'localtime') AS visit_date, a.title, b.url
    FROM history_visits a, history_items b
    WHERE a.history_item = b.id AND visit_date >= ?
    ORDER BY visit_time ASC
    LIMIT ?;
    """

cur.execute(query, (date_time, arg_num))

print()

for visit_date, title, url in cur.fetchall():
    print(visit_date + " " + str(title) + "\n" + url + "\n")

conn.close()
