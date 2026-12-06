import subprocess
import sys
import unittest
from pathlib import Path

TASK = Path(__file__).resolve().parents[1]

class TestMainProgram(unittest.TestCase):
    def test_word_analysis(self):
        result = subprocess.run(
            [sys.executable, str(TASK / "main.py")],
            input="sky\nis\nblue\n\n",
            cwd=TASK, capture_output=True, text=True, check=True
        )
        output = result.stdout
        self.assertIn("Program starting.", output)
        self.assertIn("- 3 Words", output)
        self.assertIn("- 9 Characters", output)
        self.assertIn("- 3.00 Average word length", output)
        self.assertIn("Program ending.", output)

if __name__ == "__main__":
    unittest.main()
