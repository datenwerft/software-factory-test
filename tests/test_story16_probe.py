import unittest


class Story16GateProbe(unittest.TestCase):
    def test_deliberate_failure(self):
        self.assertEqual("gate-red", "gate-green", "Story 1.6 deliberate failure")
