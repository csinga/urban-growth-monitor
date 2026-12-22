import json
from pathlib import Path
import unittest

import growth as model


class TestAnalysis(unittest.TestCase):
    def setUp(self):
        self.sample = json.loads(Path(__file__).with_name('example.json').read_text(encoding="utf-8"))

    def test_infill(self):
        r=model.analyze(dict(before=["111","101","111"],after=["111"]*3,resolution_m=100))
        self.assertEqual(r["hectares"]["I"],1)

    def test_missing(self):
        r=model.analyze(dict(before=["?0"],after=["11"],resolution_m=30))
        self.assertEqual(r["change"], ["??"])

    def test_misaligned(self):
        self.sample["before"].pop()
        with self.assertRaises(ValueError):
            model.analyze(self.sample)


if __name__ == "__main__":
    unittest.main()
