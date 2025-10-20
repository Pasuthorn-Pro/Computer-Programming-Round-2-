def group_anagrams(words):
    # length -> (sorted_letters -> list of words)
    by_len = {}
    for w in words:
        L = len(w)
        key = "".join(sorted(w))
        if L not in by_len:
            by_len[L] = {}
        by_len[L].setdefault(key, []).append(w)

    result = {}
    for L, keymap in by_len.items():
        groups = [sorted(g) for g in keymap.values()]           # จัดกลุ่ม + เรียงในกลุ่ม
        groups.sort(key=lambda g: (-len(g), g))                  # เรียงตามขนาดกลุ่มมาก→น้อย แล้วค่อยตามตัวสะกด
        result[L] = groups
    return result


# (Optional) Additional challenge: เรียงตาม "ความถี่รวม" ของคำในแต่ละกลุ่ม (รองรับอินพุตที่มีคำซ้ำ)
def group_anagrams_by_frequency(words):
    # นับความถี่คำ
    freq = {}
    for w in words:
        freq[w] = freq.get(w, 0) + 1

    # length -> (sorted_letters -> list of words (unique))
    by_len = {}
    for w in words:
        L = len(w)
        key = "".join(sorted(w))
        if L not in by_len:
            by_len[L] = {}
        bucket = by_len[L].setdefault(key, [])
        if w not in bucket:
            bucket.append(w)

    result = {}
    for L, keymap in by_len.items():
        # คำนวณความถี่รวมของแต่ละกลุ่ม
        groups = []
        for g in keymap.values():
            total = sum(freq[w] for w in g)
            groups.append((total, sorted(g)))
        # เรียงตามความถี่รวมมาก→น้อย แล้วค่อยตามตัวสะกดในกลุ่ม
        groups.sort(key=lambda x: (-x[0], x[1]))
        result[L] = [g for _, g in groups]
    return result


# ตัวอย่างทดสอบ
words = ["bat", "tab", "cat", "act", "tac", "rat", "tar", "art", "star", "rats"]
print(group_anagrams(words))
# {
#   3: [["bat","tab"], ["act","cat","tac"], ["art","rat","tar"]],
#   4: [["rats","star"]]
# }
