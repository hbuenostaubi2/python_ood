import unittest
from word_list_class import WordList


class TestWordList(unittest.TestCase):
    """Unit tests for the WordList class."""

    def setUp(self):
        """Set up test data that runs before each test."""
        self.test_words = ["apple", "banana", "cherry"]
        self.word_list = WordList(self.test_words, "Vegetables")

    def test_get_words(self):
        """Test the get_words getter method."""
        expected = "Words in list: apple, banana, cherry"
        result = self.word_list.get_words()
        self.assertEqual(result, expected)

    def test_format_words_static(self):
        """Test the static format_words method."""
        words = ["hello", "world"]
        expected = "HELLO | WORLD"
        result = WordList.format_words(words)
        self.assertEqual(result, expected)

    def test_public_variable(self):
        """Test that the public variable is accessible."""
        self.assertEqual(self.word_list.category, "Vegetables")

    def test_public_variable_modification(self):
        """Test that the public variable can be modified."""
        self.word_list.category = "Vegetables"
        self.assertFalse(self.word_list.category =="Fruits")


if __name__ == "__main__":
    unittest.main()
