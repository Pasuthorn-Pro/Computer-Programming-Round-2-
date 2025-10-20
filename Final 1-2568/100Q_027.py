def build_set(test_inputs=None):
    numbers = set()
    i = 0

    while len(numbers) < 5:
        if test_inputs is not None:
            # ใช้ค่าจำลองจากลิสต์แทน input จริง
            num = test_inputs[i]
            i += 1
            print("Enter an integer:", num)
        else:
            num = int(input("Enter an integer: "))

        if num in numbers:
            print("Duplicate value, try again.")
        else:
            numbers.add(num)
    
    return numbers


# ตัวอย่างจำลอง input
print(build_set([10, 20, 10, 30, 40, 50]))
# Output: {10, 20, 30, 40, 50}
