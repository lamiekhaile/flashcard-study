"""Tests for the Flashcard class."""

import unittest
from io import StringIO
from unittest.mock import patch

from flashcard import Flashcard


class TestFlashcard(unittest.TestCase):
    """Unit tests for the Flashcard class."""

    def setUp(self):
        """Set up a sample Flashcard."""
        self.card = Flashcard("What is 2+2?", "4")

    def test_init(self):
        """Test initialization of attributes."""
        self.assertEqual("What is 2+2?", self.card.question)
        self.assertEqual("4", self.card.answer)

    def test_str(self):
        """Test string representation."""
        self.assertEqual("Answer: 4", str(self.card))

    def test_check_answer_true(self):
        """Test check_answer with correct input."""
        self.assertTrue(self.card.check_answer("4"))

    def test_check_answer_false(self):
        """Test check_answer with incorrect input."""
        self.assertFalse(self.card.check_answer("5"))

    def test_check_answer_case_insensitive(self):
        """Test check_answer ignoring case."""
        card = Flashcard("Topic?", "Python")
        self.assertTrue(card.check_answer("python"))

    @patch("sys.stdout", new_callable=StringIO)
    def test_display(self, mock_output):
        """Test display output."""
        self.card.display()
        self.assertEqual("Question: What is 2+2?\n", mock_output.getvalue())


if __name__ == "__main__":
    unittest.main()