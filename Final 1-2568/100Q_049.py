def toggle_case(s):
    result = ""
    for ch in s:
        if ch.islower():
            result += ch.upper()
        elif ch.isupper():
            result += ch.lower()
        else:
            result += ch
    return result

# ตัวอย่างทดสอบ
print(toggle_case("Hello World!"))
# Output: "hELLO wORLD!"
