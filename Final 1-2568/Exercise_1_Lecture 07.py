# ข้อมูลจากรูป
survey_results = [
    ["Python", "JavaScript", "C++"],        # 1
    ["Python", "JavaScript", "C#"],         # 2
    ["Python", "Java"],                     # 3
    ["Python", "C++", "JavaScript"],        # 4
    ["Python", "JavaScript", "C++", "Java"] # 5
]

sets = [set(lst) for lst in survey_results]

# 1) ภาษาที่ทุกคนเลือก (intersection)
all_chosen = set.intersection(*sets)

# นับความถี่ของแต่ละภาษา
freq = {}
for s in sets:
    for lang in s:
        freq[lang] = freq.get(lang, 0) + 1

# 2) ภาษาที่มีคนเลือกแค่คนเดียว
only_one = {lang for lang, c in freq.items() if c == 1}

# 3) จำนวนภาษาที่ไม่ซ้ำทั้งหมด
unique_count = len(freq)

# 4) ภาษาที่ถูกเลือกโดย "พอดี 2 คน"
exactly_two = {lang for lang, c in freq.items() if c == 2}

# 5) คู่ผู้เข้าร่วมที่มีชุดภาษาตรงกันทุกตัว (ดัชนี 1-based)
same_sets = []
for i in range(len(sets)):
    for j in range(i+1, len(sets)):
        if sets[i] == sets[j]:
            same_sets.append([i+1, j+1])

print("1.", all_chosen)
print("2.", only_one)
print("3.", unique_count)
print("4.", exactly_two)
print("5.", same_sets)
