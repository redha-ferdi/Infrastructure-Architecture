import copy
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from tools.capacity import estimate

ROOT = Path(__file__).resolve().parents[1]
BASE = json.loads((ROOT / "examples/cluster.json").read_text())


class TestCapacity(unittest.TestCase):
    def test_baseline(self):
        r = estimate(BASE)
        self.assertEqual(r["surviving_hosts"], 3)
        self.assertTrue(r["within_limits"])
        self.assertEqual(r["metrics"]["cpu_core_equivalents"]["margin"], 14.4)

    def test_overload(self):
        self.assertFalse(estimate(dict(BASE, ram_demand_gib=700))["within_limits"])

    def test_storage_overload(self):
        self.assertFalse(estimate(dict(BASE, storage_demand_gib=15000))["within_limits"])

    def test_exact_limit(self):
        r = estimate(dict(BASE, growth_ratio=0, cpu_demand=76.8))
        self.assertTrue(r["metrics"]["cpu_core_equivalents"]["within_limit"])

    def test_one_host_rejected(self):
        with self.assertRaises(ValueError):
            estimate(dict(BASE, hosts=1))

    def test_invalid_inputs(self):
        for key, value in (("ram_demand_gib", -1), ("cpu_limit_ratio", 1.1),
                           ("cpu_demand", float("nan")), ("growth_ratio", True)):
            with self.subTest(key=key):
                with self.assertRaises(ValueError):
                    estimate(dict(BASE, **{key: value}))

    def test_no_mutation(self):
        original = copy.deepcopy(BASE)
        estimate(BASE)
        self.assertEqual(BASE, original)

    def test_cli_return_codes(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "input.json"
            for data, expected in ((BASE, 0), (dict(BASE, hosts=1), 2),
                                   (dict(BASE, cpu_demand=100), 1)):
                p.write_text(json.dumps(data))
                proc = subprocess.run([sys.executable, str(ROOT / "tools/capacity.py"), str(p)],
                                      capture_output=True, text=True)
                self.assertEqual(proc.returncode, expected, proc.stderr)


if __name__ == "__main__":
    unittest.main()
