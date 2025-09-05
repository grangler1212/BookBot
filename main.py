from stats import *
import sys

if len(sys.argv) < 2: 
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)
file_path = sys.argv[1]

def main():
    print(f'''============ BOOKBOT ============
Analyzing book found at {file_path}...
----------- Word Count ----------''')
    print(f"Found {map_to_book(file_path, num_words)} total words")
    print("--------- Character Count -------")
    for item in get_sorted_alphabetical_dict(map_to_book(file_path, count_letters)):
        print(f"{item[0]}: {item[1]}")
    print("============= END ===============")

main()