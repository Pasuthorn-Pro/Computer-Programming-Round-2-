def prime_in_range(start:int, end:int)->tuple:
    prime = []
    for num in range(start, end+1):
        if num % 2 != 0 and num % 3 != 0:
            prime.append(num)
    total = sum(prime)

    return prime,total


print(prime_in_range(10,20))