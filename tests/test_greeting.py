import unittest

from greeting import greet


class GreetingTests(unittest.TestCase):
    def test_greets_by_name(self):
        self.assertEqual(greet("Ada"), "Hello, Ada!")

    def test_empty_name_returns_generic_greeting(self):
        self.assertEqual(greet(""), "Hello!")

    def test_whitespace_name_returns_generic_greeting(self):
        self.assertEqual(greet("   "), "Hello!")

    def test_mixed_whitespace_name_returns_generic_greeting(self):
        self.assertEqual(greet("\t \n"), "Hello!")


if __name__ == "__main__":
    unittest.main()
