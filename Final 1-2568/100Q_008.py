def separate_by_index(s):
    even_chars = ""
    odd_chars = ""
    
    for i in range(len(s)):
        if i % 2 == 0:
            even_chars += s[i]
        else:
            odd_chars += s[i]
    
    return even_chars, odd_chars

# ตัวอย่างทดสอบ
print(separate_by_index("Hello World"))
