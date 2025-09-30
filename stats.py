def number_of_words(n):
    word_count = len(n.split())
    return word_count


def count_character_times(p):
    char_counts = {}
    for char in p:
        if char.lower() in char_counts:
            char_counts[char.lower()] += 1
        else:
            char_counts[char.lower()] = 1
    return char_counts

def sort_on(items):
    return items[num]

def sorted_dictionary(q):
    sorted_dict = sorted(q.items(), key=lambda item:item[1], reverse=True)
    return sorted_dict
