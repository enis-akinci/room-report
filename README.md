# Room Report

Which study rooms get the most booked time? This Python utility imports a CSV into an in-memory SQLite database and ranks rooms by confirmed minutes. It uses only the standard library.

```sh
python3 report.py bookings.csv
python3 -m unittest -v
```

| Room | Confirmed bookings | Minutes |
| --- | ---: | ---: |
| Atlas | 2 | 120 |
| Orion | 1 | 60 |

The sample includes a cancelled two-hour booking for Orion. Filtering before aggregation prevents it from inflating the result.

Use the sample header and one row per reservation with a unique ID, same-day HH:MM times and a status of confirmed or cancelled. The report sums durations, so overlapping bookings count separately. It measures booked time, not physical attendance.

An independent learning exercise built with AI assistance using synthetic data.
