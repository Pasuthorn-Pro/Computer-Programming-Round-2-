def character_frequency(*args):
    combined = "".join(args)  # รวมสตริงทั้งหมดเข้าด้วยกัน
    freq = {}
    
    for ch in combined:
        freq[ch] = freq.get(ch, 0) + 1  # นับจำนวนครั้งที่แต่ละตัวอักษรปรากฏ
    
    return freq

# ตัวอย่างทดสอบ
print(character_frequency("hello", "world", "test", "case", "example"))