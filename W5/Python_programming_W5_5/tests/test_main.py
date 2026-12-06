import subprocess
import sys
import unittest
from pathlib import Path

MAIN = Path(__file__).resolve().parents[1] / "main.py"

class TestMain(unittest.TestCase):
    def test_counter_increase_and_reset(self):
        result = subprocess.run([sys.executable, str(MAIN)], input="2\\n1\\n3\\n1\\n0\\n", capture_output=True, text=True, check=True)
        self.assertIn("Current count - 1", result.stdout)
        self.assertIn("Current count - 0", result.stdout)

if __name__ == "__main__":
    unittest.main()
