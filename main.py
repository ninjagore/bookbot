from stats import *
import sys

def get_book_text(filepath):
    with open(filepath) as f:
        file_contents = f.read()
    return file_contents


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    grab_book = get_book_text(sys.argv[1])
    present_to_console = str(number_of_words(grab_book))
    character_count = count_character_times(grab_book)
    sorted_character_count = sorted_dictionary(character_count)
    print("============ BOOKBOT ============")
    print("Analyzing book found at books/frankenstein.txt...")
    print("Word Count")
    print("Found", present_to_console, "total words")
    print("Character Count")
    for key, value in sorted_character_count:
        if key.isalpha():
            print(f"{key}: {value}")


main()

