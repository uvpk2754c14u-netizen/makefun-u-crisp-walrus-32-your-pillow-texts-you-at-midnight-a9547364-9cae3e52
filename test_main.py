#!/usr/bin/env python3

import unittest
import os
import sys

# Add parent directory to path so we can import main
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from main import ANSWER

class TestMakeFunEntry(unittest.TestCase):
    """Test the MakeFun competition entry output."""

    def setUp(self):
        """Create temp output directory for testing."""
        self.test_dir = "test_output"
        self.test_path = os.path.join(self.test_dir, "entry.txt")
        if not os.path.exists(self.test_dir):
            os.makedirs(self.test_dir)
        # Clean up test file from previous runs
        if os.path.exists(self.test_path):
            os.remove(self.test_path)

    def tearDown(self):
        """Clean up test directory."""
        if os.path.exists(self.test_dir):
            os.rmdir(self.test_dir)

    def test_exact_answer_written(self):
        """Test that the exact answer is written to the output file."""
        # Run main with test path
        sys.argv = ["main.py", self.test_path]
        import main  # Reload or import fresh

        # Read and verify content
        with open(self.test_path, "r", encoding="utf-8") as f:
            content = f.read()

        self.assertEqual(content, ANSWER, "Output should contain the exact answer string")

    def test_single_line(self):
        """Test that the output is exactly one line (no extraneous newlines)."""
        with open(self.test_path, "r", encoding="utf-8") as f:
            content = f.read()
            lines = content.splitlines()

        self.assertEqual(len(lines), 1, "Output should be exactly one line")

    def test_length__is_76_chars(self):
        """Test that the answer is exactly 76 characters long."""
        self.assertEqual(len(ANSWER), 76, "The answer must be exactly 76 characters")

    def test_no_trailing_newline(self):
        """Test that there is no trailing newline in the output."""
        with open(self.test_path, "r", encoding="utf-8") as f:
            content = f.read()

        if content:
            self.assertFalse(content.endswith("\n"), "Output should not have trailing newline")

    def test_content__is_not_empty(self):
        """Test that the output is not empty."""
        with open(self.test_path, "r", encoding="utf-8") as f:
            content = f.read()

        self.assertGreater(len(content), 0, "Output should not be empty")

if __name__ == "__main__":
    unittest.main()
