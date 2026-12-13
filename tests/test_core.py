import unittest
from robot_clock_segment_witness import run
fixture = {'ticks': [100, 104, 121, 2, 2], 'max_gap': 8}
class DomainTests(unittest.TestCase):
    def test_domain_result(self):
        self.assertEqual(run(fixture), {'segments': 2, 'boundaries': [{'index': 2, 'delta': 17, 'segment': 0, 'status': 'cadence_gap'}, {'index': 3, 'delta': -119, 'segment': 1, 'status': 'clock_reset'}, {'index': 4, 'delta': 0, 'segment': 1, 'status': 'duplicate_timestamp'}]})
    
    def test_empty_series_and_threshold_boundary(self):
        self.assertEqual(run({"ticks":[],"max_gap":1})["segments"],0)
        self.assertEqual(run({"ticks":[1,2],"max_gap":1})["boundaries"],[])
