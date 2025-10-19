def num_words(text):
    '''
    takes a text as a string
    returns the number of words in the string
    '''
    word_list = text.split()
    number = len(word_list)
    return number

def count_chars(text):
    '''
    takes book txt as a string
    returns # times character (including symbols) is in the string as dict
    '''
    lower_text = text.lower()

    counting_dict = {}

    for char in lower_text:
        if char in counting_dict:
            counting_dict[char] += 1
        else:
            counting_dict[char] = 1
    
    return counting_dict

def sort_on(items):
    return items["num"]

def sort_results(char_dict):
    '''
    takes dictionary of char occurrence
    returns sorted list of dicts of char and num occurences
    '''
    char_list = []
    for char in char_dict:
        new_dict = {}
        new_dict["char"] = char
        new_dict["num"] = char_dict[char]
        char_list.append(new_dict)

    char_list.sort(reverse = True, key = sort_on)
    return char_list

