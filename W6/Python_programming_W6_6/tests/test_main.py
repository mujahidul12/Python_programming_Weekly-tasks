import tempfile
import unittest
from pathlib import Path

from main import cipherText, saveCipheredText


class CipherTests(unittest.TestCase):
    def test_rot13_upper_and_lowercase(self):
        self.assertEqual(cipherText("Hello World"), "Uryyb Jbeyq")

    def test_other_characters_stay_the_same(self):
        self.assertEqual(cipherText("Hello, 123!"), "Uryyb, 123!")

    def test_rot13_twice_returns_original(self):
        text = "Abc XYZ"
        self.assertEqual(cipherText(cipherText(text)), text)

    def test_save_ciphered_text(self):
        with tempfile.TemporaryDirectory() as folder:
            file_path = Path(folder) / "cipher.txt"
            saveCipheredText("Uryyb\nJbeyq", str(file_path))
            self.assertEqual(file_path.read_text(encoding="utf-8"), "Uryyb\nJbeyq\n")


if __name__ == "__main__":
    unittest.main()
