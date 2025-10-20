def collect_unique_words(inputs=None):
    words = []       # เก็บลำดับคำ
    seen = set()     # เช็กซ้ำเร็วขึ้น O(1)
    i = 0

    while len(words) < 5:
        if inputs is not None:
            if i >= len(inputs):
                break  # หมดค่าจำลอง
            word = inputs[i]
            i += 1
            print("Enter a word:", word)
        else:
            try:
                word = input("Enter a word: ")
            except (EOFError, KeyboardInterrupt):
                print("No interactive input available.")
                break

        if word and word not in seen:
            words.append(word)
            seen.add(word)
        else:
            print("Duplicate word, try again.")

    return words

#print(collect_unique_words(["apple", "banana", "apple", "cherry", "date", "elderberry"]))
# Output: ['apple', 'banana', 'cherry', 'date', 'elderberry']
