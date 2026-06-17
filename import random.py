import random

# list of words
word_list = ["apple", "mango", "grapes", "banana", "orange"]

# choose a random word
secret_word = random.choice(word_list)

# store guessed letters
letters_guessed = []

# number of wrong chances
chances = 6

print("=== Welcome to Hangman Game ===")
print("Guess the word one letter at a time")

# game loop
while chances > 0:

    hidden_word = ""
    completed = True

    # show guessed letters and hide remaining
    for letter in secret_word:
        if letter in letters_guessed:
            hidden_word += letter + " "
        else:
            hidden_word += "_ "
            completed = False

    print("\nWord:", hidden_word)

    # if word completed
    if completed:
        print("You Won! The word is:", secret_word)
        break

    # take input from user
    guess = input("Enter a letter: ").lower()

    # check if already entered
    if guess in letters_guessed:
        print("You already guessed this letter.")
        continue

    # save guessed letter
    letters_guessed.append(guess)

    # check correct or wrong
    if guess in secret_word:
        print("Correct Guess!")
    else:
        chances -= 1
        print("Wrong Guess!")
        print("Remaining chances:", chances)

# game over
if chances == 0:
    print("\nGame Over!")
    print("The correct word was:", secret_word)
