def is_anagram(s1, s2):
    lst = []
    lst2 = []

    for i in s1:
        lst.append(i)
    for i in s2:
        lst2.append(i)
    slst = sorted(lst)
    slst2 = sorted(lst2)
    if slst == slst2:
        return True
    else:
        return False
    
print(is_anagram("listen", "silent"))
print(is_anagram("python", "typhoon"))
print(is_anagram("hello", "world"))