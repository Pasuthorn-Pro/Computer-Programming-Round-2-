def find_single_occurrence_numbers(numbers: list) -> list:
    seen = []
    more = []
    result = []

    for i in numbers:
        if i in seen:
            more.append(i)
        else:
            seen.append(i)
    for i in seen:
        if i not in more:
            result.append(i)
    return result

print(find_single_occurrence_numbers([4, 5, 6, 4, 7, 5, 8]))
print(find_single_occurrence_numbers([1, 2, 2, 3, 3, 4, 4]))
print(find_single_occurrence_numbers([1, 1, 1, 1, 1]))