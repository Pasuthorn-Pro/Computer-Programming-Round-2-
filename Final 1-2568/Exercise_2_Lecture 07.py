# Data from the slide
performance_data = {
    "Sales": {
        "Alice":  [80, 85, 88, 90],
        "Bob":    [70, 75, 78, 80],
        "Charlie":[60, 65, 70, 72],
    },
    "Engineering": {
        "David": [90, 92, 94, 95],
        "Eve":   [85, 88, 87, 90],
        "Frank": [88, 87, 86, 85],
    },
    "HR": {
        "Grace": [70, 72, 74, 76],
        "Heidi": [65, 68, 70, 73],
        "Ivan":  [60, 62, 64, 66],
    }
}

def avg(nums):
    return sum(nums) / len(nums)

def is_continuous_improve(scores):
    for i in range(len(scores)-1):
        if not (scores[i] < scores[i+1]):
            return False
    return True

# 1) Average score per employee
avg_scores = {}
for dept, people in performance_data.items():
    avg_scores[dept] = {}
    for name, scores in people.items():
        avg_scores[dept][name] = avg(scores)

# 2) Top performer in each department
top_performers = {}
for dept, people in avg_scores.items():
    # (name, average)
    best_name = None
    best_score = -1
    for name, a in people.items():
        if a > best_score:
            best_name, best_score = name, a
    top_performers[dept] = (best_name, best_score)

# 3) Department with highest average (department-wide mean of employee averages)
best_dept = None
best_dept_avg = -1
for dept, people in avg_scores.items():
    dept_mean = sum(people.values()) / len(people)
    if dept_mean > best_dept_avg:
        best_dept, best_dept_avg = dept, dept_mean

# 4) Employees with continuous improvement
improvers = {}
for dept, people in performance_data.items():
    improvers[dept] = []
    for name, scores in people.items():
        if is_continuous_improve(scores):
            improvers[dept].append(name)

# 5) Summary report
print("Average Performance Scores:", avg_scores)
print("Top Performers:", top_performers)
print("Best Department:", best_dept, best_dept_avg)
print("Continuous Improvers:", improvers)

print("\nSummary Report:")
for dept in performance_data:
    print(f"Department: {dept}")
    for name, a in avg_scores[dept].items():
        print(f"  {name}: Average Score = {a:.2f}")
    tp_name, tp_score = top_performers[dept]
    print(f"Top Performer: {tp_name} with Average Score = {tp_score:.2f}")
print(f"\nBest Department: {best_dept} with Average Score = {best_dept_avg:.2f}")
