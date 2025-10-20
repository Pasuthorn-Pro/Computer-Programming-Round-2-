def search_countries_by_letter(country_data, letter):
    letter = letter.lower()
    result = []

    for name in country_data.values():
        if name.lower().startswith(letter):
            result.append(name)

    return sorted(result)

# ตัวอย่างทดสอบ
country_data = {
    "+1": "United States",
    "+44": "United Kingdom",
    "+91": "India",
    "+81": "Japan",
    "+49": "Germany",
    "+86": "China"
}

print(search_countries_by_letter(country_data, "U"))
# Output: ['United Kingdom', 'United States']
