def find_repeated_substrings(s: str) -> list:
    check = []
    result = []
    for i in range(len(s)):
        for a in range(2, len(s)+1-i):
            check.append(s[i:i+a])
    count = {}
    for a in check:
        if a in count:
            count[a] += 1
        else:
            count[a] = 1
    for key,value in count.items():
        if value > 1:
            result.append(key)
    return sorted(result)

print(find_repeated_substrings("banana"))
print(find_repeated_substrings("banana"))
print(find_repeated_substrings("abcabcabc"))
print(find_repeated_substrings("aaaa"))