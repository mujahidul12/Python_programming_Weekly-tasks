import tempfile
import unittest
from pathlib import Path

from main import analyseNumbers, readValues


class NumberAnalyticsTests(unittest.TestCase):
    def test_read_values(self):
        with tempfile.TemporaryDirectory() as folder:
            file_path = Path(folder) / "numbers.txt"
            file_path.write_text("10\n43\n", encoding="utf-8")
            self.assertEqual(readValues(str(file_path)), "10;43")

    def test_analyse_numbers(self):
        self.assertEqual(analyseNumbers("10;43"), "2;53;43;26.50")

    def test_single_number(self):
        self.assertEqual(analyseNumbers("8"), "1;8;8;8.00")


if __name__ == "__main__":
    unittest.main()
