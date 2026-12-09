
import unittest
from app import add, greet

class TestApplication(unittest.TestCase):

    def test_addition(self):
        self.assertEqual(add(10, 20), 30)

    def test_greeting(self):
        self.assertEqual(greet("Uma"), "Hello, Uma!")

if __name__ == "__main__":
    unittest.main()
