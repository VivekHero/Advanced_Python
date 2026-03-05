def return_longest_word(words):
    maximum_length = 0
    maximum_length_word = ""
    for word in words:
        if len(word) > maximum_length:
            maximum_length = len(word)
            maximum_length_word = word
    return maximum_length, maximum_length_word

if __name__ == "__main__":
    sentence = input("Enter string to find the longest word: ")
    words = sentence.split(" ")
    longest_word = return_longest_word(words)

    print(f"Longest word is in {sentence}: {longest_word}")