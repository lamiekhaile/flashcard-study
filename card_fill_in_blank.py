"""FillInTheBlank class for Project 3."""

from flashcard import Flashcard


class FillInTheBlank(Flashcard):
    """Represents a fill-in-the-blank flashcard."""

    def __init__(self, question, answer):
        """Initialize a fill-in-the-blank card."""
        super().__init__(question, answer)

    def check_answer(self, user_input):
        """Check if the user input matches the answer (case-sensitive)."""
        return user_input == self.answer

    def get_options(self):
        """Return available answer options."""
        return ["short answer"]
