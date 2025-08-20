def find_permutation(s: str) -> list:
    if len(s) == 1:
        return [s]
    result = []
    for i in range(len(s)):
        char = s[i]
        remain = s[:i] + s[i+1:]
        for a in find_permutation(remain):
            result.append(char + a)
    return result

print(find_permutation("abc"))
print(find_permutation("dog"))