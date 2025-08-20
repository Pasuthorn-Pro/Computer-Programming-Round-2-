def word_frequency(text: str) -> dict:
    import string
    for p in string.punctuation:
        text = text.lower().replace(p,'')
    count = {}
    for i in text.split():
        if i in count:
            count[i] += 1
        else:
            count[i] = 1
    return count

print(word_frequency("Hello world! Hello everyone."))
print(word_frequency("This is a test. This test is easy."))
print(word_frequency("Python is fun. Fun fun fun!"))
print(word_frequency("One word , one word."))