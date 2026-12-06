import subprocess
import sys
import unittest
from pathlib import Path


TASK_FOLDER = Path(__file__).resolve().parents[1]


def run_program(filename, inputs):
    process = subprocess.Popen(
        [sys.executable, str(TASK_FOLDER / filename)],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    stdout, stderr = process.communicate("\n".join(inputs))
    if process.returncode != 0:
        raise AssertionError(f"Program failed:\n{stderr}")
    return stdout


class TestWeek2Tasks(unittest.TestCase):

    def test_task_5_word_operations(self):
        output = run_program("A2_T5.py", ["icecream", "1", "5", "1"])
        self.assertIn("in reverse it is 'maerceci'", output)
        self.assertIn("inserted word length is 8", output)
        self.assertIn("Last character is 'm'", output)
        self.assertIn("sliced to the defined substring is 'cecr'", output)

    def test_task_6_hex_color(self):
        output = run_program("A2_T6.py", ["#FF0080"])
        self.assertIn("- Red FF", output)
        self.assertIn("- Green 00", output)
        self.assertIn("- Blue 80", output)


if __name__ == "__main__":
    unittest.main()
