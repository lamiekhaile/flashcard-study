"""Tests for the MultipleChoiceCard class."""

import unittest
from io import StringIO
from unittest.mock import patch

from card_multiple_choice import MultipleChoiceCard


class TestMultipleChoiceCard(unittest.TestCase):
    """Unit tests for the MultipleChoiceCard class."""

    def setUp(self):
        """Set up a sample MultipleChoiceCard."""
        self.options = {
            "A": "Mercury",
            "B": "Earth",
            "C": "Zed",
            "D": "Mars"
        }

        self.card = MultipleChoiceCard(
            "What planet do humans currently reside?",
            "B",
            self.options
        )

    def test_init(self):
        """Test initialization of attributes."""
        self.assertEqual("What planet do humans currently reside?", self.card.question)
        self.assertEqual("B", self.card.answer)
        self.assertEqual(self.options, self.card.options)

    def test_str(self):
        """Test string representation."""
        self.assertEqual("Answer: B", str(self.card))

    def test_check_answer_true(self):
        """Test check_answer with correct input."""
        self.assertTrue(self.card.check_answer("b"))

    def test_check_answer_false(self):
        """Test check_answer with incorrect input."""
        self.assertFalse(self.card.check_answer("a"))

    def test_get_options(self):
        """Test get_options method."""
        self.assertEqual(["A", "B", "C", "D"], self.card.get_options())

    @patch("sys.stdout", new_callable=StringIO)
    def test_display(self, mock_output):
        """Test display output."""
        self.card.display()
        expected = (
            "Question: What planet do humans currently reside?\n"
            "A: Mercury\n"
            "B: Earth\n"
            "C: Zed\n"
            "D: Mars\n"
        )
        self.assertEqual(expected, mock_output.getvalue())


if __name__ == "__main__":
    unittest.main()