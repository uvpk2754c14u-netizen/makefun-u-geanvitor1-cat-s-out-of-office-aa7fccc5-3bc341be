import unittest
import sys
import os
import tempfile
import shutil

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from main import ANSWER, main


class TestMakeFunEntry(unittest.TestCase):
    def test_answer_text(self):
        expected = "Auto-reply: my human is on vacation, so I am in charge now. All meetings are cancelled, the sunbeam is booked until 3, and your email has been knocked off the desk."
        self.assertEqual(ANSWER, expected)

    def test_answer_length(self):
        self.assertGreaterEqual(len(ANSWER), 1)
        self.assertLessEqual(len(ANSWER), 199)

    def test_single_line(self):
        self.assertNotIn("\n", ANSWER)
        self.assertNotIn("\r", ANSWER)

    def test_output_file(self):
        tmpdir = tempfile.mkdtemp()
        try:
            output_path = os.path.join(tmpdir, "entry.txt")
            main(output_path)
            with open(output_path, "r", encoding="utf-8") as f:
                content = f.read()
            expected = "Auto-reply: my human is on vacation, so I am in charge now. All meetings are cancelled, the sunbeam is booked until 3, and your email has been knocked off the desk."
            self.assertEqual(content, expected)
            # No trailing newline
            self.assertFalse(content.endswith("\n"))
        finally:
            shutil.rmtree(tmpdir)


if __name__ == "__main__":
    unittest.main()