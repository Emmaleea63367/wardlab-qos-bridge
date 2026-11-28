import json
import subprocess
import sys
import unittest

from lab.feed import read_events, read_json


class FeedTests(unittest.TestCase):
    def test_input_timeline_and_filter(self):
        expected = list(read_events())
        self.assertGreater(len(expected), 9)
        event_type = expected[0]["kind"]
        output = subprocess.check_output(
            [sys.executable, "-m", "lab.feed", "--kind", event_type], text=True,
        )
        self.assertEqual(
            [json.loads(line) for line in output.splitlines()],
            [event for event in expected if event["kind"] == event_type],
        )

    def test_device_receipt_does_not_change_reading(self):
        readings = read_json("sites.json")["readings"]
        name = next(iter(readings))
        read = {"op": "read", "name": name}
        submit = {"op": "submit", "name": name, "reference": "case-1", "document": {"sample": 3}}
        other = {**submit, "document": {"sample": 5}}
        output = subprocess.run(
            [sys.executable, "-m", "lab.feed", "--peer"],
            input="\n".join(map(json.dumps, (read, submit, submit, other, read))) + "\n",
            text=True, check=True, capture_output=True,
        ).stdout
        first, receipt, same, conflict, last = map(json.loads, output.splitlines())
        self.assertEqual(first, {"name": name, "reading": readings[name]})
        self.assertEqual(first, last)
        self.assertEqual(receipt, same)
        self.assertEqual(receipt["receipt"], "received")
        self.assertIn("error", conflict)


if __name__ == "__main__":
    unittest.main()
