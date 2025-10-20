def group_by_signature(words: list) -> list:
    cleaned_words = []
    for w in words:
        if w:
            cleaned_words.append(w)
    words = cleaned_words

    same = []
    for a in words:
        sig = ''.join(sorted(a))
        same.append(sig)
    
    pick = []
    for i in set(same):
        pick.append(i)

    result = {}
    for i in pick:
        result[i] = []
        for word in words:
            if i == ''.join(sorted(word)):
                result[i] += [word]
                
    return list(result.values())

if __name__ == "__main__":
    # Example 1
    words = ["abc", "bca", "cab", "bac", "xyz", "yxz", "zxy", "dog"]
    print(group_by_signature(words))
    # Output: [["abc", "bca", "cab", "bac"], ["xyz", "yxz", "zxy"], ["dog"]]

    # Example 2
    words = ["apple", "pale", "leap", "plea", "papel", "hello"]
    print(group_by_signature(words))
    # Output: [["apple", "papel"], ["pale", "leap", "plea"], ["hello"]]