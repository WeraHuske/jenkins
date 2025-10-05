import unittest
from app import hello  # Ubah dari 'from app.py' menjadi 'from app'

class TestApp(unittest.TestCase):
    def test_hello(self):
        self.assertEqual(hello(), "Hello, Jenkins!")

if __name__ == "__main__":
    unittest.main()
