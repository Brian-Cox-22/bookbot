import sys

if len(sys.argv) < 2:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)

def get_book_text(file_path):
    '''
    Takes a file path to a book
    returns the contents as a string
    '''
    with open(file_path) as f:
        book_contents = f.read()
    return book_contents




def main(path):
    from stats import num_words
    from stats import count_chars
    from stats import sort_results
    # turn into a string
    book = get_book_text(path)
    # split into individual words
    words = num_words(book)
    # split into characters + count
    chars = count_chars(book)
    # orders counts of chars into list + sorts
    ordered_chars = sort_results(chars)

    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {sys.argv[1]}...")
    print(f"Found {words} total words")
    print("--------- Character Count -------")
    for line in ordered_chars:
        if line["char"].isalpha():
            print(f"{line["char"]}: {line["num"]}")
        else:
            pass
    print("============= END ===============")


main(sys.argv[1])
