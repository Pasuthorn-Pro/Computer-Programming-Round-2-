def transpose_matrix(matrix):
    result = []  # สร้างเมทริกซ์ว่างไว้เก็บผลลัพธ์
    
    for j in range(len(matrix[0])):  # วนตามจำนวนคอลัมน์
        row = []
        for i in range(len(matrix)):  # วนตามจำนวนแถว
            row.append(matrix[i][j])  # สลับตำแหน่ง (i, j) → (j, i)
        result.append(row)
    
    return result

# ตัวอย่างทดสอบ
matrix1 = [[1, 2, 3, 4],
           [5, 6, 7, 8],
           [9, 10, 11, 12]]

print(transpose_matrix(matrix1))
# Output:
# [[1, 5, 9],
#  [2, 6, 10],
#  [3, 7, 11],
#  [4, 8, 12]]
