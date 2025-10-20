def count_word_occurrences(words):
    word_count = {}  # สร้าง dictionary ว่างเพื่อเก็บผลลัพธ์
    
    for word in words:
        word = word.lower()  # แปลงเป็นตัวพิมพ์เล็ก
        if word in word_count:
            word_count[word] += 1
        else:
            word_count[word] = 1
            
    return word_count

# ตัวอย่างทดสอบ
example = ["apple", "banana", "apple", "orange", "banana", "apple"]
print(count_word_occurrences(example))
# Output: {'apple': 3, 'banana': 2, 'orange': 1}
