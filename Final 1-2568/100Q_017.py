def is_word_in_list(word_list, search_term):
    for word in word_list:
        if word == search_term:
            return True
    return False

# ตัวอย่างทดสอบ
words = ["apple", "banana", "cherry", "date", "elderberry",
         "fig", "grape", "honeydew", "kiwi", "lemon"]

print(is_word_in_list(words, "cherry"))  # True
print(is_word_in_list(words, "mango"))   # False
