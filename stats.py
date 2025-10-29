def count_words(text):
    count = text.split()
    return len(count)

def count_chars(text):
    dict_text = {}
    for c in text:
        if c.lower() in dict_text:
            dict_text[c.lower()] += 1
        else: dict_text[c.lower()] = 1
    return dict_text

def sort_on_num(items):
    return items["num"]

def dict_to_list_and_sort(dic_text):
    list_of_dicts = []
    for c,n in dic_text.items():
        list_of_dicts.append({"char": c, "num": n})
    list_of_dicts.sort(reverse=True, key=sort_on_num)
    return list_of_dicts