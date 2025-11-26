from word_list_class import WordList


def main():
    my_words = ["apple", "banana", "cherry", "date"]

    my_list = WordList(my_words)
    my_second_list = WordList()

    # Use the getter to display words
    print(my_list.get_words())
    print(my_list._words)

    # Use the static method (can call without an instance)
    sample_words = ["hello", "world", "python"]
    formatted = WordList.format_words(sample_words)
    print(f"Formatted output: {formatted}")

    # Can also call static method through an instance
    print(f"Another example: {my_second_list.format_words(['dog', 'cat', 'bird'])}")


if __name__ == "__main__":
    main()
