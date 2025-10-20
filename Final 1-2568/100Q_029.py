def set_operations(set1, set2):
    union_set = set1.union(set2)
    intersection_set = set1.intersection(set2)
    return union_set, intersection_set

# ตัวอย่างทดสอบ
set1 = {'a', 'e', 'i', 'o', 'u'}
set2 = {'h', 'e', 'l', 'l', 'o'}

print(set_operations(set1, set2))
# Output: ({'a', 'e', 'i', 'o', 'u', 'h', 'l'}, {'e', 'o'})
