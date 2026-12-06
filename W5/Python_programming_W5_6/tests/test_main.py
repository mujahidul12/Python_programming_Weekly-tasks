import subprocess
import sys
import unittest
from pathlib import Path

TASK = Path(__file__).resolve().parents[1]

def run_program(inputs):
    return subprocess.run(
        [sys.executable, str(TASK / "main.py")],
        input="\n".join(inputs),
        cwd=TASK, capture_output=True, text=True, check=True
    ).stdout

class TestTallyCounter(unittest.TestCase):
    def test_show_and_exit(self):
        output = run_program(["1", "0"])
        self.assertIn("Current count - 0", output)
        self.assertIn("Exiting program.", output)

    def test_increase_and_show(self):
        output = run_program(["2", "1", "0"])
        self.assertIn("Current count - 1", output)

    def test_reset(self):
        output = run_program(["2", "3", "1", "0"])
        self.assertIn("Current count - 0", output)

    def test_unknown_option(self):
        output = run_program(["4", "0"])
        self.assertIn("Unknown option!", output)

    def test_invalid_text(self):
        output = run_program(["a", "1", "0"])
        self.assertIn("Unknown option!", output)
        self.assertIn("Current count - 0", output)

if __name__ == "__main__":
    unittest.main()
