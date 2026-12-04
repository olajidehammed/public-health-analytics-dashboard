import unittest
from pathlib import Path
from analytics import *
from generate_data import generate
ROOT = Path(__file__).resolve().parents[1]

def row(sbp,dbp,age=30,region='East'):
    return {'sbp':sbp,'dbp':dbp,'age':age,'region':region,'sex':'Female','month':'2025-01'}

class AnalyticsTests(unittest.TestCase):
    def test_threshold(self):
        self.assertTrue(elevated(row(140,80))); self.assertTrue(elevated(row(130,90))); self.assertFalse(elevated(row(139,89)))
    def test_missing_denominator(self):
        s=summarize([row(150,80),row(120,80),row(155,None)])
        self.assertEqual((s['complete_bp'],s['missing_bp'],s['flagged'],s['flagged_pct']),(2,1,1,50))
    def test_empty(self):
        self.assertIsNone(summarize([])['flagged_pct']); self.assertIsNone(summarize([row(None,80)])['mean_sbp'])
    def test_filters(self):
        a=[row(120,80,40),row(120,80,39),row(120,80,40,'West')]
        self.assertEqual(len(filter_records(a,['East'],['Female'],(40,40))),1)
        self.assertEqual(filter_records(a,[]),[])
    def test_groups(self):
        self.assertEqual([age_group(x) for x in [39,40,59,60]],['18–39','40–59','40–59','60+'])
    def test_reconciliation(self):
        rows=read_records(ROOT/'data/screenings.csv'); s=summarize(rows)
        for d in ['region','month','age_group','sex']:
            g=breakdown(rows,d)
            for k in ['records','complete_bp','missing_bp','flagged']:
                self.assertEqual(sum(x[k] for x in g),s[k])
    def test_data_integrity(self):
        rows=read_records(ROOT/'data/screenings.csv'); self.assertEqual(len(rows),1200)
        self.assertEqual(len({r['record_id'] for r in rows}),1200)
        self.assertEqual(rows,list(generate()))
    def test_unknown_dimension(self):
        with self.assertRaises(ValueError): breakdown([], 'invalid')
