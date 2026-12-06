import subprocess
import sys
import unittest
from pathlib import Path

MAIN = Path(__file__).resolve().parents[1] / "main.py"

class TestMain(unittest.TestCase):
    def test_word_operations(self):
        result = subprocess.run(
            [sys.executable, str(MAIN)],
            input="icecream\n1\n5\n1\n",
            capture_output=True, text=True, check=True
        )
        self.assertIn("in reverse it is 'maerceci'", result.stdout)
        self.assertIn("inserted word length is 8", result.stdout)
        self.assertIn("Last character is 'm'", result.stdout)
        self.assertIn("substring is 'cecr'", result.stdout)

if __name__ == "__main__":
    unittest.main()
