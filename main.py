import sys
from stats import *

def get_book_text(filepath):
    file_contents = ""
    with open(filepath) as f:
        file_contents += f.read()
    return file_contents


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    filepath = sys.argv[1]
    book_text = get_book_text(filepath)
    word_count = get_word_count(book_text)
    char_dict = get_char_count(book_text)
    sorted_dict = get_sorted_dict(char_dict)
    print("============ BOOKBOT ============")
    print("Analyzing book found at books/frankenstein.txt...")
    print("----------- Word Count ----------")
    print(f"Found {word_count} total words")
    print("--------- Character Count -------")

    for d in sorted_dict:
        if d[1].isalpha():
            print(f"{d[1]}: {d[0]}")

main()