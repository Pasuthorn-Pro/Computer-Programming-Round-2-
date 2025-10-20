def calculate_set_differences(set1, set2):
    diff1 = set1 - set2  # element ที่มีใน set1 แต่ไม่มีใน set2
    diff2 = set2 - set1  # element ที่มีใน set2 แต่ไม่มีใน set1
    return diff1, diff2

# ตัวอย่างทดสอบ
set1 = {'a', 'b', 'c'}
set2 = {'b', 'c', 'd'}

print(calculate_set_differences(set1, set2))