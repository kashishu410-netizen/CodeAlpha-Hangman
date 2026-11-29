import random

words = ["python", "computer", "college", "internet", "keyboard", "mouse", "laptop"]

word = random.choice(words)
guessed = ["_"] * len(word)
tries = 6
used_letters = []

print("=== HANGMAN GAME ===")
print("Word guess karo!")
print(" ".join(guessed))

while tries > 0 and "_" in guessed:
    print(f"\nTries bache: {tries}")
    print("Use kiye letters:", used_letters)
    letter = input("Ek letter daalo: ").lower()

    if letter in used_letters:
        print("Ye letter pehle daal chuki ho!")
        continue

    used_letters.append(letter)

    if letter in word:
        print("Sahi hai! 🎉")
        for i in range(len(word)):
            if word[i] == letter:
                guessed[i] = letter
    else:
        print("Galat! 😢")
        tries -= 1

    print(" ".join(guessed))

if "_" not in guessed:
    print(f"\nJeet gayi! Word tha: {word} 🎉")
else:
    print(f"\nHaar gayi! Word tha: {word}")