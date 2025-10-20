def remove_word(sentence, word_to_remove):
    words = sentence.split()  # แยกคำในประโยค
    result = [w for w in words if w != word_to_remove]  # เก็บคำที่ไม่ตรงกับคำที่ต้องการลบ
    return " ".join(result)  # รวมกลับเป็นประโยคใหม่

# ตัวอย่างทดสอบ
sentence = "Python is a popular programming language."
word_to_remove = "popular"
print(remove_word(sentence, word_to_remove))
# Output: "Python is a programming language."
