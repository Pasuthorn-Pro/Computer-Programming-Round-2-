score = []
for i in range(3):
    attempt_score = int(input((f"Enter Score Attempt {i+1}: ")))
    score.append(attempt_score)

total = sum(score)
average = total / len(score)
print(f"Average Score is {average}")