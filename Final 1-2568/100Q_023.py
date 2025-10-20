def create_dictionary(tuple1, tuple2):
    result = {}
    for i in range(len(tuple1)):
        result[tuple1[i]] = tuple2[i]
    return result

# ตัวอย่างทดสอบ
tuple1 = (1, 2, 3, 4)
tuple2 = ("ant", "cat", "dog", "cow")
print(create_dictionary(tuple1, tuple2))
# Output: {1: 'ant', 2: 'cat', 3: 'dog', 4: 'cow'}
