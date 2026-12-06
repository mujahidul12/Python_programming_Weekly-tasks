import subprocess
import sys
import unittest
from pathlib import Path

MAIN = Path(__file__).resolve().parents[1] / "main.py"

class TestMain(unittest.TestCase):
    def test_greeting(self):
        result = subprocess.run([sys.executable, str(MAIN)], input="Raihan\\n", capture_output=True, text=True, check=True)
        self.assertIn("Hello Raihan!", result.stdout)

if __name__ == "__main__":
    unittest.main()
