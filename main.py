from stats import count_words, count_chars, dict_to_list_and_sort
import sys

def get_book_text(path):
    with open(path) as f:
        file_content = f.read()
        return file_content

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    path = sys.argv[1]
    text = get_book_text(path)
    num_words = count_words(text)
    dict_stats = count_chars(text)
    sorted_list = dict_to_list_and_sort(dict_stats)

    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {path}...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    for l in sorted_list:
        if l["char"].isalpha():
            message = f"{l['char']}: {l['num']}"
            print(message)
    print("============= END ===============")

main()