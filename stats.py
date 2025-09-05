def num_words(file):
    sum = len(file.read().split())
    return f"{sum} words found in the document"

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