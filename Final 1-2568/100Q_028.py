def check_membership(s, value):
    return value in s

# ตัวอย่างทดสอบ
s = {1, 2, 3, 'a', 'e', 'i', 'o', 'u', "red", "green", "blue"}

print(check_membership(s, 2))        # True
print(check_membership(s, 'a'))      # True
print(check_membership(s, 'yellow')) # False
