def reverse_words(sentence):
    words = sentence.split()
    reversed_words = words[::-1]
    return ' '.join(reversed_words)

text = input("Enter a sentence: ")
result = reverse_words(text)

print("Reversed sentence:", result)