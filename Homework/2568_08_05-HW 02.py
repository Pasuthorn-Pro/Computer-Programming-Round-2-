def longest_unique_word_sequence(words: list[list[str]]) -> tuple:
    #your code here
    longest_sequences = []

    # ตัวแปรเก็บความยาวสูงสุดที่เคยเจอ
    max_length = 0

    # แปลงลิสต์ 2 มิติ (list[list[str]]) ให้กลายเป็นลิสต์เดียว
    flat_list = []
    for sublist in words:
        flat_list.extend(sublist)  # รวมทุกคำจากทุก sublist มาใส่ flat_list

    # วนลูปเริ่มต้นที่แต่ละตำแหน่งใน flat_list
    for i in range(len(flat_list)):
        current_set = set()       # ใช้เช็กว่าคำซ้ำไหม
        current_list = []         # เก็บคำในช่วงที่ไม่ซ้ำ

        # วนลูปขยายช่วงจากตำแหน่ง i ไปข้างหน้า
        for j in range(i, len(flat_list)):
            word = flat_list[j]

            # ถ้าคำนี้ซ้ำ (อยู่ใน set แล้ว)
            if word in current_set:
                break  # หยุดขยาย เพราะช่วงต้องไม่ซ้ำกัน

            # ถ้าคำยังไม่ซ้ำ → เพิ่มใน set และ list
            current_set.add(word)
            current_list.append(word)

        # เปรียบเทียบกับช่วงที่ยาวที่สุดที่เคยเจอ
        if len(current_list) > max_length:
            max_length = len(current_list)        # อัปเดตความยาวสูงสุด
            longest_sequences = [current_list]    # ล้างอันเก่า เก็บอันใหม่
        elif len(current_list) == max_length:
            longest_sequences.append(current_list)  # ยาวเท่ากัน → เก็บเพิ่ม

    # ส่งคืนผลลัพธ์: ความยาวสูงสุด + รายการช่วงที่ยาวที่สุดทั้งหมด
    return max_length, longest_sequences


words = [["apple", "banana"], ["apple"], ["cherry", "banana"]]
print(longest_unique_word_sequence(words))
# ผลลัพธ์: (3, [['banana', 'apple', 'cherry'], ['apple', 'cherry', 'banana']])

words2 = [["dog", "cat"], ["mouse", "cat"], ["bird", "dog"]]
print(longest_unique_word_sequence(words2))
# ผลลัพธ์: (4, [['mouse', 'cat', 'bird', 'dog']])