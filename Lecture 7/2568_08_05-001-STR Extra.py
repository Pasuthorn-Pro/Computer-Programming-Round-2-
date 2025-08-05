def sort_words_in_snetence(sentence):
    words = sentence.split()
    words.sort(key=str.lower)
    sorted_sentence = " ".join(words)
    return sorted_sentence

sentence = "This is a man world"
sorted_result = sort_words_in_snetence(sentence)
print("Sorted sentence:", sorted_result)