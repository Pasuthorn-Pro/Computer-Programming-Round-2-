def create_dictionary(list1, list2):
    result = {}
    for i in range(len(list1)):
        result[list1[i]] = list2[i]
    return result

# ตัวอย่างทดสอบ
list1 = [1, 2, 3, 4]
list2 = ["blue", "green", "pink", "yellow"]
print(create_dictionary(list1, list2))
# Output: {1: 'blue', 2: 'green', 3: 'pink', 4: 'yellow'}
