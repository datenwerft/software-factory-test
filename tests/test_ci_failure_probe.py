import unittest


class CiFailureProbe(unittest.TestCase):
    def test_intentional_failure(self):
        self.fail("Intentional CI failure for gate verification")
