#score = []
#for i in range(3):
    #attempt_score = int(input((f"Enter Score Attempt {i+1}: ")))
    #score.append(attempt_score)
#
#total = sum(score)
#average = total / len(score)
#print(f"Average Score is {average:.2f}")
#if average >= 95:
#   print("Congratulation \nThat's a great average")

num1, num2, num3 = [int(input(f"Enter number{i+1}: ")) for i in range(3)]
average = (num1+num2+num3)/3
print(f"average score is {average}")
if average >= 95: print("Congratulation \nThat is great average")