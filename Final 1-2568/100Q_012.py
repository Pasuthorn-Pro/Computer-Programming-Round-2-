def replace_characters(s):
    s = s.replace('a', '@').replace('A', '@')
    s = s.replace('l', '1').replace('L', '1')
    s = s.replace('o', '0').replace('O', '0')
    return s

# ตัวอย่างทดสอบ
print(replace_characters("Alpha Whale"))
