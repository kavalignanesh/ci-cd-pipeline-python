import io
import unittest
from contextlib import redirect_stdout

from app import main


class AppTests(unittest.TestCase):
    def test_main_prints_both_success_messages(self):
        output = io.StringIO()
        with redirect_stdout(output):
            main()

        self.assertEqual(
            output.getvalue(),
            "CI/CD pipeline is working 🚀\nAutomation successful\n",
        )


if __name__ == "__main__":
    unittest.main()
