def find_words_of_length(words, length):
    result = []
    for w in words:
        if len(w) == length:
            result.append(w)
    return result

# ตัวอย่างทดสอบ
words = ["apple", "banana", "cherry", "date", "fig", "grape"]
print(find_words_of_length(words, 5))
# Output: ["apple", "grape"]
