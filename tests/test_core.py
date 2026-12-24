import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'src'))
import importlib.util
_spec=importlib.util.spec_from_file_location('core', Path(__file__).resolve().parents[1]/'src'/'vapt_scope_coverage_checker'/'core.py')
core=importlib.util.module_from_spec(_spec); _spec.loader.exec_module(core)
sys.modules['core']=core
from core import analyze
import unittest
class T(unittest.TestCase):
    def test_full(self):
        r=analyze([{"asset":"a","tested":True}]); self.assertEqual(r["coverage_pct"],100.0); self.assertTrue(r["scope_complete"])
    def test_half(self):
        r=analyze([{"asset":"a","tested":True},{"asset":"b","tested":False}]); self.assertEqual(r["coverage_pct"],50.0)
    def test_critical_flag(self):
        r=analyze([{"asset":"vpn","criticality":"critical","tested":False}]); self.assertEqual(r["untested_critical_or_high"],["vpn"]); self.assertEqual(r["verdict"],"incomplete")
    def test_low_gap_verdict(self):
        r=analyze([{"asset":"blog","criticality":"low","tested":False}]); self.assertEqual(r["verdict"],"gaps-remaining")
    def test_empty(self):
        r=analyze([]); self.assertEqual(r["coverage_pct"],0.0); self.assertFalse(r["scope_complete"])
    def test_untested_list(self):
        r=analyze([{"asset":"a","tested":False},{"asset":"b","tested":True}]); self.assertEqual(r["untested"],["a"])
    def test_counts(self):
        r=analyze([{"asset":str(i),"tested":i<3} for i in range(4)]); self.assertEqual(r["tested"],3); self.assertEqual(r["total_in_scope"],4)
    def test_case_insensitive_criticality(self):
        r=analyze([{"asset":"x","criticality":"HIGH","tested":False}]); self.assertEqual(r["untested_critical_or_high"],["x"])

if __name__=='__main__': unittest.main()
