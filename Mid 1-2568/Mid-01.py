def divide_three(start:int, end:int):
    lst = []
    for i in range(start,end):
        if i % 3 == 0:
            lst.append(i)
    
    return lst

print(divide_three(10,25))