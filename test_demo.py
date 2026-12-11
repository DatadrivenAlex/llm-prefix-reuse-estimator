import unittest
from demo import analyze


class AnalyzeTest(unittest.TestCase):
    def test_exact_prefix_and_model_namespace(self):
        inputs = [{"model": m, "tokens": t} for m, t in [("a", [1,2,3,4]), ("a", [1,2,5]), ("b", [1,2,3,4])]]
        self.assertEqual([r["reused_tokens"] for r in analyze({"block_size": 2, "capacity": 8, "requests": inputs})], [0,2,0])

    def test_cache_zero(self):
        rows = analyze({"block_size": 1, "capacity": 0, "requests": [{"model": "a", "tokens": [1]}] * 2})
        self.assertEqual([r["reused_tokens"] for r in rows], [0, 0])

    def test_missing_ancestor_stops_hits(self):
        rows = analyze({"block_size": 1, "capacity": 1, "requests": [{"model": "a", "tokens": [1,2]}] * 2})
        self.assertEqual(rows[-1]["reused_tokens"], 0)
