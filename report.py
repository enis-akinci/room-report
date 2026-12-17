"""Summarize study-room reservations from a CSV file."""
import csv
import sqlite3
import sys
from contextlib import closing
from datetime import datetime

QUERY = """
SELECT room, COUNT(*) AS bookings, SUM(duration) AS minutes
FROM visits
WHERE status = 'confirmed'
GROUP BY room
ORDER BY minutes DESC, room
"""

def summary(stream):
    with closing(sqlite3.connect(":memory:")) as db:
        db.execute("""CREATE TABLE visits(
            id TEXT PRIMARY KEY, room TEXT NOT NULL, duration INTEGER NOT NULL,
            status TEXT CHECK(status IN ('confirmed', 'cancelled')))""")
        rows = csv.DictReader(stream)
        if rows.fieldnames != ['id', 'room', 'start', 'end', 'status']:
            raise ValueError("Unexpected CSV header")
        for line, row in enumerate(rows, 2):
            try:
                if None in row or not all(v and v.strip() for v in row.values()):
                    raise ValueError("Missing or extra fields")
                start, end = [datetime.strptime(row[k], "%H:%M") for k in ('start', 'end')]
                if end <= start:
                    raise ValueError("End must follow start on the same day")
                db.execute("INSERT INTO visits VALUES (?, ?, ?, ?)",
                           (row['id'], row['room'], (end-start).seconds // 60, row['status']))
            except (ValueError, sqlite3.IntegrityError) as err:
                raise ValueError(f"Row {line}: {err}") from err
        return db.execute(QUERY).fetchall()

if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python3 report.py bookings.csv")
    try:
        with open(sys.argv[1], newline="", encoding="utf-8") as source:
            result = summary(source)
    except (OSError, ValueError) as err:
        sys.exit(str(err))
    writer = csv.writer(sys.stdout)
    writer.writerow(["room", "bookings", "minutes"])
    writer.writerows(result)
