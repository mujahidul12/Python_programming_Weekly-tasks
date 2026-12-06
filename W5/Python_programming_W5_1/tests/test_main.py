import subprocess
import sys
import unittest
from pathlib import Path

MAIN = Path(__file__).resolve().parents[1] / "main.py"

class TestMain(unittest.TestCase):
    def test_program_messages(self):
        result = subprocess.run([sys.executable, str(MAIN)], capture_output=True, text=True, check=True)
        self.assertIn("Hello from main function!", result.stdout)
        self.assertIn("Program ending.", result.stdout)

if __name__ == "__main__":
    unittest.main()
