def store_student_scores(student_data):
    result = {}
    for student_id, name, score in student_data:
        result[student_id] = {"name": name, "score": score}
    return result

# ตัวอย่างทดสอบ
data = [
    ("123456", "Alice", 85.5),
    ("654321", "Bob", 92.0),
    ("112233", "Charlie", 78.0)
]

print(store_student_scores(data))
# Output:
# {
#   '123456': {'name': 'Alice', 'score': 85.5},
#   '654321': {'name': 'Bob', 'score': 92.0},
#   '112233': {'name': 'Charlie', 'score': 78.0}
# }
