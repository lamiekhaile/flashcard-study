"""Tests for the TrueFalseCard class."""

import unittest
from card_true_false import TrueFalseCard


class TestTrueFalseCard(unittest.TestCase):
    """Unit tests for the TrueFalseCard class."""

    def test_init(self):
        """Test initialization of a TrueFalseCard."""
        card = TrueFalseCard("Python is fun.", "T")
        self.assertEqual("Python is fun.", card.question)
        self.assertEqual("T", card.answer)
        self.assertEqual({"T": "True", "F": "False"}, card.options)


if __name__ == "__main__":
    unittest.main()