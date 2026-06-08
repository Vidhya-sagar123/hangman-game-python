import random

# List of predefined words
words = ["apple", "mango", "grape", "tiger", "table"]

# Randomly select a word
word = random.choice(words)

# Variables
guessed_letters = []
wrong_guesses = 0
max_wrong = 6

# Welcome message
print("=================================")
print("      WELCOME TO HANGMAN")
print("=================================")

# Main game loop
while wrong_guesses < max_wrong:

    display_word = ""

    # Display guessed letters and hide others
    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)

    # Check winning condition
    if "_" not in display_word:
        print("\nCongratulations! You guessed the word correctly.")
        break

    # User input
    guess = input("Enter a letter: ").lower()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one alphabet.")
        continue

    # Check already guessed
    if guess in guessed_letters:
        print("You already guessed that letter.")

    # Correct guess
    elif guess in word:
        guessed_letters.append(guess)
        print("Correct Guess!")

    # Wrong guess
    else:
        guessed_letters.append(guess)
        wrong_guesses += 1
        print("Wrong Guess!")
        print("Remaining chances:", max_wrong - wrong_guesses)

# Game over condition
if wrong_guesses == max_wrong:
    print("\nGame Over!")
    print("The word was:", word)

print("\nThank you for playing Hangman!")