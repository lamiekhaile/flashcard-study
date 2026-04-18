"""Tests for the FillInTheBlank class."""

import unittest
from card_fill_in_blank import FillInTheBlank


class TestFillInTheBlank(unittest.TestCase):
    """Unit tests for the FillInTheBlank class."""

    def setUp(self):
        """Set up a sample FillInTheBlank card."""
        self.card = FillInTheBlank("Capital of France?", "Paris")

    def test_init(self):
        """Test initialization of attributes."""
        self.assertEqual("Capital of France?", self.card.question)
        self.assertEqual("Paris", self.card.answer)

    def test_str(self):
        """Test string representation of the card."""
        self.assertEqual("Answer: Paris", str(self.card))

    def test_check_answer_true(self):
        """Test check_answer with correct input."""
        self.assertTrue(self.card.check_answer("Paris"))

    def test_check_answer_false(self):
        """Test check_answer with incorrect input."""
        self.assertFalse(self.card.check_answer("paris"))

    def test_get_options(self):
        """Test get_options method."""
        self.assertEqual(["short answer"], self.card.get_options())


if __name__ == "__main__":
    unittest.main()