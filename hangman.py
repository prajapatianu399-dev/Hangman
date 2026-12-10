
import random

words = ["python", "computer", "coding", "program"]

word = random.choice(words)

guessed_letters = []
wrong_guesses = 0
max_attempts = 6

print("================================")
print("       HANGMAN GAME")
print("================================")

while wrong_guesses < max_attempts:

    display = ""

    for letter in word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "

    print("\nWord:", display)
    print("Wrong Attempts:", wrong_guesses)

    if all(letter in guessed_letters for letter in word):
        print("Congratulations! You Won!")
        break

    guess = input("Guess a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Enter only one alphabet!")
        continue

    if guess in guessed_letters:
        print("Letter already guessed!")
        continue

    guessed_letters.append(guess)

    if guess in word:
        print("Correct Guess!")
    else:
        print("Wrong Guess!")
        wrong_guesses += 1

if wrong_guesses == max_attempts:
    print("\nGame Over!")
    print("Correct Word:", word)

print("\nThank you for playing!")
