import subprocess
import sys
import unittest
from pathlib import Path

TASK = Path(__file__).resolve().parents[1]

class TestMain(unittest.TestCase):
    def test_summarizes_csv_dataset(self):
        result = subprocess.run([sys.executable, str(TASK / "main.py")], input="A7_T5_D1.csv\n", cwd=TASK, capture_output=True, text=True, check=True)
        self.assertIn("Electricity consumption summary", result.stdout)
        self.assertIn("Program ending.", result.stdout)

if __name__ == "__main__":
    unittest.main()
