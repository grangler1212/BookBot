def map_to_book(path_to_file, func):
    with open(path_to_file) as file:
        return func(file)
    
def num_words(file):
    sum = len(file.read().split())
    return sum

def get_book_text(file):
    return file.read()

def count_letters(file):
    characters = list(file.read().lower())
    dict = {}
    for c in characters:
        if c in dict:
            dict[c] = dict[c] + 1
        else:
            dict[c] = 1
    return dict

def get_sorted_alphabetical_dict(dictionary):
    filtered_dict = {key for key in dictionary.items() if key[0].isalpha()}
    return sorted(filtered_dict, reverse=True, key=lambda x:x[1])