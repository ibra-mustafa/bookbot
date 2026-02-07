from stats import get_words_count
import sys

def get_book_text(path):
    with open(path) as f:
        fileContent = f.read()
        return fileContent


def main():
    if(len(sys.argv) == 2):
        relativePath = sys.argv[1]
        result = get_words_count(get_book_text(relativePath))
        print(f"----------- Word Count ----------")
        print( f"  Found {len(get_book_text(relativePath).split())} total words")
        for item in result:
            if item['char'].isalpha() :
                print(f"- {item['char']}: {item['num']}")
    else:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
main()
