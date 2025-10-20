def store_student_info(student_data):
    result = {}
    for student_id, nickname in student_data:
        result[student_id] = nickname
    return result

# ตัวอย่างทดสอบ
data = [("123456", "Alice"), ("654321", "Bob"), ("112233", "Charlie")]
print(store_student_info(data))
# Output: {'123456': 'Alice', '654321': 'Bob', '112233': 'Charlie'}
