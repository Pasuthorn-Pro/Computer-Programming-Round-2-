def divied_find(n: int):
    lst = []
    for i in range(1,n+1):
        if n % i == 0:
            lst.append(i)
    
    return lst



print(divied_find(20))