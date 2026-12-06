import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

MAIN = Path(__file__).resolve().parents[1] / "main.py"

class TestMain(unittest.TestCase):
    def test_register_login_and_profile(self):
        with tempfile.TemporaryDirectory() as temp:
            result = subprocess.run(
                [sys.executable, str(MAIN)],
                input="2\ntestuser\nsecret\n1\ntestuser\nsecret\n1\n3\n0\n",
                cwd=temp, capture_output=True, text=True, check=True
            )
            self.assertIn("User registration completed!", result.stdout)
            self.assertIn("Login successful!", result.stdout)
            self.assertIn("Username: testuser", result.stdout)
            stored = (Path(temp) / "credentials.txt").read_text()
            self.assertNotIn("secret", stored)

if __name__ == "__main__":
    unittest.main()
