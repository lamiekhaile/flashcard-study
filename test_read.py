"""Tests for the ReadCSV class."""

import unittest
import os
from read_csv import ReadCSV


class TestReadCSV(unittest.TestCase):
    """Unit tests for the ReadCSV class."""

    def setUp(self):
        """Create a temporary CSV file for testing."""
        self.filename = "test_questions.csv"
        with open(self.filename, "w") as file:
            file.write("Card Type,Question,A,B,C,D,Answer\n")
            file.write("true false,Python uses indentation.,True,False,,,T\n")
            file.write("fill in blank,Capital of France?,,,,,Paris\n")

    def tearDown(self):
        """Remove the temporary CSV file after testing."""
        if os.path.exists(self.filename):
            os.remove(self.filename)

    def test_init(self):
        """Test initialization of the ReadCSV object."""
        reader = ReadCSV()
        self.assertEqual([], reader.data)

    def test_read_data(self):
        """Test reading data from a CSV file."""
        reader = ReadCSV()
        result = reader.read_data(self.filename)

        # check number of rows
        self.assertEqual(2, len(result))

        # check first row
        self.assertEqual("true false", result[0]["Card Type"])
        self.assertEqual("Python uses indentation.", result[0]["Question"])
        self.assertEqual("T", result[0]["Answer"])

        # check second row
        self.assertEqual("fill in blank", result[1]["Card Type"])
        self.assertEqual("Capital of France?", result[1]["Question"])
        self.assertEqual("Paris", result[1]["Answer"])


if __name__ == "__main__":
    unittest.main()