from stats import count_words, sorted_counted_characters
import sys

if len(sys.argv) != 2:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)
else:
    filepath = sys.argv[1]
def main():
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {filepath}")
    print("----------- Word Count ----------")
    print(f"Found {count_words(filepath)} total words")
    print("------- Character Count ---------")
    for key in sorted_counted_characters(filepath):
        if key['char'].isalpha():
         print(f"{key['char']}: {key['num']}")
    print("============= END ===============")
main()