import io
import unittest
from report import summary

class ReportTest(unittest.TestCase):
    def run_report(self, data):
        return summary(io.StringIO("id,room,start,end,status\n" + data))

    def test_sample(self):
        with open("bookings.csv") as f:
            self.assertEqual(summary(f), [('Atlas', 2, 120), ('Orion', 1, 60)])

    def test_empty(self):
        self.assertEqual(self.run_report(""), [])

    def test_reject_invalid(self):
        row = "1,A,11:00,12:00,confirmed\n"
        for bad in [row+row, row.replace("12:", "10:"), row.replace("confirmed","unknown")]:
            with self.subTest(data=bad), self.assertRaises(ValueError):
                self.run_report(bad)
