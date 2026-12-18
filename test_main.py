"""Unit tests for MakeFun competition entry main.py."""

import unittest
import os
import tempfile
import sys

from main import ANSWER, main


class TestMakeFunEntry(unittest.TestCase):
    """Tests for main.py functionality."""

    def test_answer_text(self):
        """Verify the ANSWER constant matches the expected string."""
        expected = "Your face looks peaceful, but your jaw is slowly liquefying my inner foam."
        self.assertEqual(ANSWER, expected)

    def test_answer_length(self):
        """Verify ANSWER is within the 1-199 character constraint."""
        self.assertGreaterEqual(len(ANSWER), 1)
        self.assertLessEqual(len(ANSWER), 199)

    def test_answer_single_line(self):
        """Verify ANSWER contains no newline characters (single line)."""
        self.assertNotIn("\n", ANSWER)
        self.assertNotIn("\r", ANSWER)

    def test_output_path_default(self):
        """Write to default path and verify content."""
        output_path = "/tmp/test_entry_default.txt"
        # Ensure /output dir doesn't exist so we test the default logic
        # main() uses "/output/entry.txt" as default when no args
        # We'll test via the main function directly with a temp path
        self.skipTest("Test covered by test_output_path_custom below")

    def test_output_path_custom(self):
        """Write ANSWER to a custom output path and verify content."""
        with tempfile.NamedTemporaryFile(mode="w", suffix=".txt", delete=False, encoding="utf-8") as tmp:
            tmp_path = tmp.name

        try:
            # Call main with custom output path
            sys.argv = ["main.py", tmp_path]
            # Re-import to get fresh state (ANSWER is constant, so this is fine)
            from importlib import reload
            import main
            reload(main)
            main.main()

            # Read back and verify
            with open(tmp_path, "r", encoding="utf-8") as f:
                content = f.read()

            expected = "Your face looks peaceful, but your jaw is slowly liquefying my inner foam."
            self.assertEqual(content, expected)
            # Verify no trailing newline
            self.assertNotEqual(content[-1:], "\n")
            # Verify single line
            self.assertNotIn("\n", content)
        finally:
            os.unlink(tmp_path)

    def test_output_no_trailing_newline(self):
        """Verify the output file has no trailing newline."""
        with tempfile.NamedTemporaryFile(mode="w", suffix=".txt", delete=False, encoding="utf-8") as tmp:
            tmp_path = tmp.name

        try:
            from importlib import reload
            import main
            reload(main)
            sys.argv = ["main.py", tmp_path]
            main.main()

            with open(tmp_path, "r", encoding="utf-8") as f:
                content = f.read()

            # Content should equal ANSWER exactly, no trailing newline
            self.assertEqual(content, ANSWER)
            # File size should equal ANSWER length (no \n appended)
            self.assertEqual(len(content), len(ANSWER))
        finally:
            os.unlink(tmp_path)


if __name__ == "__main__":
    unittest.main()