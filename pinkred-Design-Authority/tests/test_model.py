# Redha Ferdi | pinkred
import unittest,sys,json,re
from pathlib import Path
R=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(R/"tools"))
from model import load,capacity,compare,readiness
class TestModel(unittest.TestCase):
 def setUp(self): self.d=load()
 def test_baseline(self):
  r=capacity(self.d["capacity"]);self.assertAlmostEqual(r["cpu_ratio"],1.875);self.assertAlmostEqual(r["ram_pct"],375/460*100);self.assertEqual(r["storage_pct"],62.5);self.assertTrue(r["passes"])
 def test_excess_growth(self): self.assertFalse(capacity(self.d["capacity"],100)["passes"])
 def test_two_failures(self): self.assertFalse(capacity(self.d["capacity"],25,2)["passes"])
 def test_no_failure(self): self.assertTrue(capacity(self.d["capacity"],25,0)["passes"])
 def test_invalid(self):
  with self.assertRaises(ValueError): capacity(self.d["capacity"],25,3)
 def test_tco(self): self.assertEqual([x["tco"] for x in compare(self.d)],[510,450,525])
 def test_sensitivity(self): self.assertEqual(compare(self.d,3,20)[1]["tco"],510)
 def test_score(self): self.assertEqual([round(x["score"],2) for x in compare(self.d)],[3.8,4.3,3.3])
 def test_weights(self): self.assertEqual(sum(w["weight"] for w in self.d["weights"]),100)
 def test_gates(self):
  ids=[g["id"] for g in self.d["gates"]];self.assertFalse(readiness(self.d,ids[:-1]));self.assertTrue(readiness(self.d,ids));self.assertFalse(readiness(self.d,[]))
 def test_unknown_gate(self):
  with self.assertRaises(ValueError): readiness(self.d,["INVALID"])
 def test_dependencies(self):
  seen=set()
  for w in self.d["roadmap"]: self.assertTrue(set(w["depends"])<=seen);seen.add(w["id"])
 def test_js_data(self):
  s=(R/"18-Architecture-Dashboard/data.js").read_text(encoding="utf-8")
  self.assertEqual(json.loads(s.split("const CASE = ",1)[1].strip().rstrip(";")),self.d)
 def test_relative_markdown_links(self):
  for p in R.rglob("*.md"):
   for link in re.findall(r"\]\(([^)]+)\)",p.read_text(encoding="utf-8")):
    if "://" not in link and not link.startswith("#"): self.assertTrue((p.parent/link.split("#")[0]).exists(),f"{p}: {link}")
if __name__=="__main__":unittest.main()
