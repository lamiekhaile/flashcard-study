"""Flashcard class for Project 3."""


class Flashcard:
    """Represents a basic flashcard with a question and answer."""

    def __init__(self, question, answer):
        """Initialize a flashcard with a question and answer."""
        self.question = question
        self.answer = answer

    def __str__(self):
        """Return the answer in the required string format."""
        return f"Answer: {self.answer}"

    def check_answer(self, user_input):
        """Return True if the user input matches the answer ignoring case."""
        return user_input.lower() == self.answer.lower()

    def display(self):
        """Print the question in the required format."""
        print(f"Question: {self.question}")