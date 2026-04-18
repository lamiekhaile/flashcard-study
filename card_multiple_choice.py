"""MultipleChoiceCard class for Project 3."""

from flashcard import Flashcard


class MultipleChoiceCard(Flashcard):
    """Represents a multiple choice flashcard."""

    def __init__(self, question, answer, options):
        """Initialize a multiple choice card with question, answer, and options."""
        super().__init__(question, answer)
        self.options = options

    def display(self):
        """Display the question and all answer choices."""
        super().display()
        for key, values in self.options.items():
            print(f"{key}: {values}")

    def get_options(self):
        """Return a list of option keys."""
        lst = []

        for i in self.options:
            lst.append(i)

        return lst
