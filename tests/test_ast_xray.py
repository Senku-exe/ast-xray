import unittest
from ast_xray.core import analyze_source, find_cycles

class TestAstXray(unittest.TestCase):
    def test_complexity_and_mutable_default(self):
        src = "def f(x=[]):\n    if x and len(x) > 1:\n        for i in x:\n            pass\n"
        rep = analyze_source(src)
        self.assertEqual(len(rep["mutable_defaults"]), 1)
        self.assertGreaterEqual(rep["functions"][0]["complexity"], 4)
        self.assertEqual(rep["functions"][0]["max_nesting"], 2)

    def test_tarjan_cycle_detection(self):
        g = {"a": ["b"], "b": ["c"], "c": ["a"], "d": ["a"]}
        cycles = find_cycles(g)
        self.assertEqual(cycles, [["a", "b", "c"]])
