import unittest
from unittest.mock import patch
import main

class TestMain(unittest.TestCase):
    @patch("builtins.input", side_effect=["not-a-number", "5"])
    def test_get_number_retries_invalid_input(self, mock_input):
        self.assertEqual(main.get_number("Number: "), 5.0)

    @patch("builtins.input", side_effect=["0"])
    @patch("sys.stdout")
    def test_menu_can_exit(self, mock_stdout, mock_input):
        main.main()
        self.assertTrue(mock_stdout.write.called)

if __name__ == "__main__":
    unittest.main()
