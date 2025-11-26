class WordList:
    """A simple class that manages a list of words."""

    def __init__(self, words=None, category='Fruits'):
        """Initialize with a list of words passed from main."""
        self._words = words

        self.category = category

    def get_words(self):
        """Returns the list of words as a formatted string."""
        return f"Words in list: {', '.join(self._words)}"

    @staticmethod
    def format_words(word_list):
        """Takes a list of words and returns them in uppercase, separated by ' | '."""
        uppercase_words = [word.upper() for word in word_list]
        return " | ".join(uppercase_words)
