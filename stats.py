def get_book_text(filepath):
    with open(filepath, 'r', encoding='utf-8') as file:
        return file.read()
def count_words(filepath):
    text = get_book_text(filepath)
    words = text.split()
    return len(words)
def count_characters(filepath):
    text = get_book_text(filepath)
    chars = { }
    for char in text:
        char_lower = char.lower()
        if char_lower not in chars:
            chars[char_lower] = 0
            chars[char_lower] += 1
        else:
            chars[char_lower] += 1
    return chars
def sorted_counted_characters(filepath):
    char_count = count_characters(filepath)
    chars_list = []
    for c, n in char_count.items():
        chars_list.append({"char": c, "num": n}) # add to list
    chars_list.sort(key=sort_on, reverse=True)     
    return chars_list
def sort_on(item):
    return item["num"]
