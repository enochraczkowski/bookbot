def get_word_count(book_text):
    words = book_text.split()
    word_count = 0
    for word in words:
        word_count += 1
    return word_count

def get_char_count(book_text):
    book_text_lower = book_text.lower()
    char_count = {}
    for char in book_text_lower:
        if char not in char_count:
            char_count[char] = 1
        else:
            new_val = int(char_count[char]) + 1
            char_count[char] = new_val
    return char_count

def sort_on(items):
    return items["num"]

def get_sorted_dict(char_dict):
    dict_sorted = {"char": [], "num": []}
    for key in char_dict:
        dict_sorted["char"].append(key)
        dict_sorted["num"].append(int(char_dict[key]))
    combined = list(zip(dict_sorted["num"], dict_sorted["char"]))
    combined.sort(reverse=True)
    return combined