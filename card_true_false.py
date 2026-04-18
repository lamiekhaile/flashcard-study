"""TrueFalseCard class for Project 3."""

from card_multiple_choice import MultipleChoiceCard


class TrueFalseCard(MultipleChoiceCard):
    """Represents a true/false flashcard."""

    def __init__(self, question, answer):
        """Initialize a true/false card with predefined options."""
        options = {'T': 'True', 'F': 'False'}
        super().__init__(question, answer, options)
