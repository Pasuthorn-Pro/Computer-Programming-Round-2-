def remove_word_from_list(words, word):
    while word in words:   # วนลูปจนกว่าจะไม่เจอคำนี้ในลิสต์แล้ว
        words.remove(word)
    return words

# ตัวอย่างทดสอบ
example = ["apple", "banana", "cherry", "date", "elderberry",
           "fig", "grape", "honeydew", "blueberry", "cherry", "kiwi", "lemon"]

print(remove_word_from_list(example, "cherry"))
# Output: ['apple', 'banana', 'date', 'elderberry', 'fig', 'grape', 'honeydew', 'kiwi', 'lemon']
