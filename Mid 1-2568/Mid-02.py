def divide_ThreenFour(start:int, end:int):
    lst = []
    for i in range(start,end):
        if i % 3 == 0 and i % 4 == 0:
            lst.append(i)
    
    return lst

print(divide_ThreenFour(10,50))