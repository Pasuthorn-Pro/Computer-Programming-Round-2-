def check_prime(n: int):
    check_num = []
    for i in range(1, n+1):
        if n % i == 0:
            check_num.append(i)
    if len(check_num) == 2:
        return "Is prime"
    else:
        return "Is not prime"
            
        
        
print(check_prime(17))