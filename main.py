from stats import *

def map_to_book(path_to_file, func):
    with open(path_to_file) as file:
        return func(file)
    

def main():
    #print(map_to_book("books/frankenstein.txt", get_book_text))
    print(map_to_book("books/frankenstein.txt", num_words))
    #print(map_to_book("books/frankenstein.txt", count_letters))


main()