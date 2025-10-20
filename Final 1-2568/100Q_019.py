def sum_matrices(matrix1, matrix2):
    result = []  # สร้างเมทริกซ์ว่างไว้เก็บผลลัพธ์
    
    for i in range(len(matrix1)):  # วนทีละแถว
        row = []
        for j in range(len(matrix1[i])):  # วนทีละคอลัมน์
            row.append(matrix1[i][j] + matrix2[i][j])  # บวกค่าที่ตำแหน่งเดียวกัน
        result.append(row)
    
    return result

# ตัวอย่างทดสอบ
m1 = [[1, 2, 3, 4],
      [5, 6, 7, 8],
      [9, 10, 11, 12]]

m2 = [[4, 3, 2, 1],
      [4, 3, 2, 1],
      [4, 3, 2, 1]]

print(sum_matrices(m1, m2))
# Output: [[5, 5, 5, 5], [9, 9, 9, 9], [13, 13, 13, 13]]
