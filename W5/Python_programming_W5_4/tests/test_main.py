import subprocess
import sys
import unittest
from pathlib import Path

MAIN = Path(__file__).resolve().parents[1] / "main.py"

class TestMain(unittest.TestCase):
    def test_rectangle_area(self):
        result = subprocess.run([sys.executable, str(MAIN)], input="2\\n3\\n", capture_output=True, text=True, check=True)
        self.assertIn("Area is 6.0²", result.stdout)

if __name__ == "__main__":
    unittest.main()
