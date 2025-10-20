def separate_even_odd(numbers):
    even_list = []
    odd_list = []

    for n in numbers:
        if n % 2 == 0:
            even_list.append(n)
        else:
            odd_list.append(n)
    
    return even_list, odd_list

# ตัวอย่างทดสอบ
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print(separate_even_odd(numbers))