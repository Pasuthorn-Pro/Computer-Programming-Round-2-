print("KPH\t  MPH")
print("--------------")
for kph in range(60,130+1,10):
    mph = kph*0.6214
    print(kph,"\t", format(mph, ".2f"))