import unittest
from io import StringIO
from unittest.mock import patch

from study_session import StudySession


class TestStudySession(unittest.TestCase):

    def setUp(self):
        self.session = StudySession()

    def test_init(self):
        self.assertEqual(0, self.session.num_correct)
        self.assertEqual(0, self.session.total_answered)
        self.assertIsInstance(self.session.cards, list)

    def test_str_zero(self):
        self.assertEqual("0%", str(self.session))

    def test_str_percent(self):
        self.session.num_correct = 3
        self.session.total_answered = 4
        self.assertEqual("75%", str(self.session))

    def test_get_cards(self):
        cards = self.session.get_cards("questions.csv")
        self.assertIsInstance(cards, list)
        self.assertTrue(len(cards) > 0)

    @patch("sys.stdin", new=StringIO("f\nT\n"))
    @patch("sys.stdout", new_callable=StringIO)
    def test_start(self, mock_output):
        session = StudySession()
        session.cards = session.cards[:1]
        session.start()
        output = mock_output.getvalue()

        self.assertIn("Question:", output)
        self.assertIn("Correct!", output)
        self.assertIn("Answered Correctly", output)
        self.assertIn("Total Answered", output)
        self.assertIn("Percent", output)

    @patch("sys.stdin", new=StringIO("x\ny\n"))
    @patch("sys.stdout", new_callable=StringIO)
    def test_start_both_wrong(self, mock_output):
        session = StudySession()
        session.cards = session.cards[:1]
        session.start()
        output = mock_output.getvalue()

        self.assertIn("Incorrect. Please try again.", output)
        self.assertIn("Answer Options:", output)
        self.assertIn("Incorrect. The correct answer is", output)
        self.assertIn("Answered Correctly", output)
        self.assertIn("Total Answered", output)
        self.assertIn("Percent", output)


if __name__ == "__main__":
    unittest.main()