def longest_unique_word_sequence(words: list[list[str]]) -> tuple:
    #your code here
    # เก็บลิสต์ของช่วงคำที่ยาวที่สุด
    longest_sequences = []

    # เก็บค่าความยาวสูงสุด
    max_length = 0

    # รวมคำจาก list 2D เป็น list 1D
    flat_list = []
    for sublist in words:
        flat_list.extend(sublist)

    # วนลูปเลือก "ตำแหน่งเริ่มต้น" ของช่วงคำ
    for start_index in range(len(flat_list)):
        seen_words = set()      # เก็บคำที่เจอแล้วในช่วงปัจจุบัน
        current_sequence = []   # เก็บคำในช่วงปัจจุบัน

        # วนลูปขยายช่วงจาก "ตำแหน่งเริ่มต้น" ไปข้างหน้า
        for end_index in range(start_index, len(flat_list)):
            current_word = flat_list[end_index]

            # ถ้าคำนี้เคยเจอแล้วในช่วง → หยุด
            if current_word in seen_words:
                break

            # ถ้ายังไม่ซ้ำ → เก็บใน set และ list
            seen_words.add(current_word)
            current_sequence.append(current_word)

        # เช็กว่าช่วงปัจจุบันยาวกว่าที่เคยเจอหรือไม่
        if len(current_sequence) > max_length:
            max_length = len(current_sequence)
            longest_sequences = [current_sequence]
        elif len(current_sequence) == max_length:
            longest_sequences.append(current_sequence)

    return max_length, longest_sequences


# ทดสอบการทำงาน
words = [["apple", "banana"], ["apple"], ["cherry", "banana"]]
print(longest_unique_word_sequence(words))
# ➤ (3, [['banana', 'apple', 'cherry'], ['apple', 'cherry', 'banana']])

words2 = [["dog", "cat"], ["mouse", "cat"], ["bird", "dog"]]
print(longest_unique_word_sequence(words2))
# ➤ (4, [['mouse', 'cat', 'bird', 'dog']])