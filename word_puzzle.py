"""
Author: Olaribigbe King David
Purpose: Word Guessing Game
Instructor: Mark Colton
"""

# Creative Additions: 
# Extra feature: The secret word is chosen randomly from a list,
# and the player has a maximum of 10 guesses before the game ends.

import random
print("\n===================================")
print("Welcome to the word guessing game!")
print("===================================")

# Pick a random word from a list
word_list = ["mosiah", "temple", "python", "script", "coding"]
secret_word = random.choice(word_list)
word_length = len(secret_word)

print("Your hint is:", " ".join(["_"] * word_length))

guesses = 0
correct = False
max_guesses = 10

while not correct and guesses < max_guesses:
    guess = input("What is your guess? ").strip()
    guesses += 1

    # Check length
    if len(guess) != word_length:
        print("Your guess must have", word_length, "letters.")
        continue

    # Check if correct
    if guess.lower() == secret_word:
        correct = True
        break

    # Build hint
    hint = []

    for i in range(word_length):
        if guess[i].lower() == secret_word[i]:
            hint.append(guess[i].upper()) 

        elif guess[i].lower() in secret_word:
            hint.append(guess[i].lower()) 

        else:
            hint.append("_")
            
    print("Your guess was not correct.")
    print("Your hint is:", " ".join(hint))

if correct:
    print("Congratulations! You guessed it!")
    print("It took you", guesses, "guesses.")
    
else:
    print("Sorry, you ran out of guesses.")
    print("The secret word was:", secret_word)
