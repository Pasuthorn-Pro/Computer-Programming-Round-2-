survey_results = [
    ["Python", "JavaScript", "C++"],        # P1
    ["Python", "JavaScript", "C#"],         # P2
    ["Python", "Java"],                     # P3
    ["Python", "C++", "JavaScript"],        # P4
    ["Python", "JavaScript", "C++", "Java"] # P5
]

per_person = [set(lst) for lst in survey_results]

all_chosen = per_person[0].copy()
for s in per_person[1:]:
    all_chosen &= s

counts = {}
for lst in survey_results:
    for lang in lst:
        counts[lang] = counts.get(lang, 0) + 1
chosen_by_one = [lang for lang, c in counts.items() if c == 1]

for lst in survey_results:
    unique_langs |= set(lst)   # union กันเรื่อย ๆ
num_unique = len(unique_langs)

chosen_by_two = [lang for lang, c in counts.items() if c == 2]

groups = {}
for i, s in enumerate(per_person, start=1):
    key = tuple(sorted(s))  # ใช้ tuple เป็น key
    if key not in groups:
        groups[key] = []
    groups[key].append(i)
same_favorites = [idxs for idxs in groups.values() if len(idxs) > 1]


print("1) Languages chosen by ALL:", all_chosen)
print("2) Languages chosen by ONLY ONE:", chosen_by_one)
print("3) Number of UNIQUE languages:", num_unique)
print("4) Languages chosen by EXACTLY TWO:", chosen_by_two)
print("5) Participants with the SAME favorites:", same_favorites)