def scanner(words):
    counter = 0
    for letter in words:
        if letter.lower() in "aeiou":
            counter += 1

    print(f"La palabra ingresada tiene {counter} vocales")

words = input("Enter a word: ")

scanner(words)

