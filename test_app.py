import unittest
from app.py import hello

class TestApp(unittest.TestCase):
    def test_hello(self):
        self.assertEqual(hello(), "Hello, Jenkins!")

if __name__ == "__main__":
    unittest.main()
