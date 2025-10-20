def insert_at_front(words):
    result = []  # สร้างลิสต์ว่าง
    
    for word in words:
        result.insert(0, word)  # แทรกคำใหม่ไว้ที่ตำแหน่งแรกของลิสต์
    
    return result

# ตัวอย่างทดสอบ
example = ["apple", "banana", "cherry"]
print(insert_at_front(example))
# Output: ['cherry', 'banana', 'apple']
