"""ReadCSV class for Project 3."""

import csv


class ReadCSV:
    """Reads flashcard data from a CSV file."""

    def __init__(self):
        """Initialize an empty data list."""
        self.data = []

    def read_data(self, filename):
        """Read CSV data from a file and store it as a list of dictionaries."""
        with open(filename, newline='') as file:
            reader = csv.DictReader(file)

            for row in reader:
                self.data.append(row)

        return self.data
