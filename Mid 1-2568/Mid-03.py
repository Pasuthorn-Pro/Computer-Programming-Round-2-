def non_divide_Three_Four_Five(start:int, end:int):
    lst = []
    for i in range(start,end):
        if i % 3 != 0 and i % 4 != 0 and i % 5 != 0:
            lst.append(i)
    
    return lst

print(non_divide_Three_Four_Five(10,25))