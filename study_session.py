"""StudySession class for Project 3."""

from read_csv import ReadCSV
from card_true_false import TrueFalseCard
from card_fill_in_blank import FillInTheBlank
from card_multiple_choice import MultipleChoiceCard


class StudySession:
    """Handles running a flashcard study session in the terminal."""

    def __init__(self):
        """Initialize the study session with counters and cards."""
        self.num_correct = 0
        self.total_answered = 0
        self.cards = self.get_cards("questions.csv")

    def __str__(self):
        """Return the percentage of correct answers."""
        if self.total_answered == 0:
            return "0%"
        return f"{round((self.num_correct/self.total_answered)*100)}%"
    
    def get_cards(self, filename):
        """Create card objects from CSV data."""
        read = ReadCSV()
        p1 = read.read_data(filename)
        cards = []

        for row in p1:
            if row['Card Type'] == 'true false':
                p2 = TrueFalseCard(row['Question'], row['Answer'])
                cards.append(p2)
            elif row['Card Type'] == 'multiple choice':
                options = {"A": row["A"], "B": row["B"], "C": row["C"], 'D': row["D"]}
                p3 = MultipleChoiceCard(row['Question'], row['Answer'], options)
                cards.append(p3)
            elif row['Card Type'] == 'fill in blank':
                p4 = FillInTheBlank(row["Question"], row["Answer"])
                cards.append(p4)

        return cards
    
    def start(self):
        """Run the study session loop and handle user interaction."""
        for card in self.cards:
            card.display()
            ans = input("Answer: ")
            self.total_answered += 1
            if card.check_answer(ans):
                print("Correct!")
                self.num_correct += 1
            else:
                print("Incorrect. Please try again.")
                print(f"Answer Options: {', '.join(card.get_options())}")
                ans = input("Answer: ")
                self.total_answered += 1
                if card.check_answer(ans):
                    print("Correct!")
                    self.num_correct += 1
                else:
                    print(f"Incorrect. The correct answer is {card.answer}.")

        print(f"Answered Correctly : {self.num_correct}")
        print(f"Total Answered     : {self.total_answered}")
        print(f"Percent            : {str(self)}")


if __name__ == "__main__":
    s = StudySession()
    s.start()
