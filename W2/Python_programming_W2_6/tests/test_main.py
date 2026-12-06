import subprocess
import sys
import unittest
from pathlib import Path

MAIN = Path(__file__).resolve().parents[1] / "main.py"

class TestMain(unittest.TestCase):
    def test_hex_color_components(self):
        result = subprocess.run(
            [sys.executable, str(MAIN)],
            input="#FF0080\n",
            capture_output=True, text=True, check=True
        )
        self.assertIn("- Red FF", result.stdout)
        self.assertIn("- Green 00", result.stdout)
        self.assertIn("- Blue 80", result.stdout)

if __name__ == "__main__":
    unittest.main()
