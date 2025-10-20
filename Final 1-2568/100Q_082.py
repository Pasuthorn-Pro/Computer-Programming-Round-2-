def find_permutations(s):
    # กรณีฐาน: ถ้ามีตัวอักษรเดียว คืนค่านั้นเป็นลิสต์
    if len(s) == 1:
        return [s]
    
    perms = []  # ลิสต์เก็บผลลัพธ์ทั้งหมด
    
    for i in range(len(s)):
        # ตัวอักษรที่เลือกไว้
        current = s[i]
        # ส่วนที่เหลือหลังจากเอาตัวนี้ออก
        remaining = s[:i] + s[i+1:]
        
        # เรียกฟังก์ชันซ้ำเพื่อหาการสลับของตัวที่เหลือ
        for p in find_permutations(remaining):
            perms.append(current + p)
    
    return sorted(perms)  # เรียงลำดับก่อนคืนค่า

# ตัวอย่างทดสอบ
print(find_permutations("abc"))
# Output: ['abc', 'acb', 'bac', 'bca', 'cab', 'cba']

print(find_permutations("dog"))
# Output: ['dgo', 'dog', 'gdo', 'god', 'odg', 'ogd']