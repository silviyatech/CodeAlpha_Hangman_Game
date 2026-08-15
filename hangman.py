import random

# ============================================
# CodeAlpha Internship
# Project: Hangman Game
# Developed by: Silviya Vellappan
# ============================================

# List of words
words = [
    "python",
    "computer",
    "developer",
    "keyboard",
    "internet",
    "software",
    "database",
    "algorithm",
    "network",
    "programming"
]

# Hangman Stages
hangman_stages = [
"""
  +---+
  |   |
      |
      |
      |
      |
=========
""",
"""
  +---+
  |   |
  O   |
      |
      |
      |
=========
""",
"""
  +---+
  |   |
  O   |
  |   |
      |
      |
=========
""",
"""
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========
""",
"""
  +---+
  |   |
  O   |
 /|\\  |
      |
      |
=========
""",
"""
  +---+
  |   |
  O   |
 /|\\  |
 /    |
      |
=========
""",
"""
  +---+
  |   |
  O   |
 /|\\  |
 / \\  |
      |
=========
"""
]


def play_game():

    secret_word = random.choice(words)
    guessed_letters = []
    hidden_word = ["_"] * len(secret_word)
    lives = 6

    print("=" * 55)
    print("              HANGMAN GAME")
    print("=" * 55)
    print("\nGuess the hidden word!")

    while lives > 0 and "_" in hidden_word:

        print(hangman_stages[6 - lives])
        print("\nWord :", " ".join(hidden_word))
        print(f"Lives Remaining : {lives}")
        print("Guessed Letters :", " ".join(guessed_letters))

        guess = input("\nEnter a letter: ").lower().strip()

        # Validation
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter only ONE alphabet.")
            continue

        # Duplicate Guess
        if guess in guessed_letters:
            print("You already guessed that letter.")
            continue

        guessed_letters.append(guess)

        # Correct Guess
        if guess in secret_word:

            print("Correct Guess!")

            for i in range(len(secret_word)):
                if secret_word[i] == guess:
                    hidden_word[i] = guess

        else:
            print("Wrong Guess!")
            lives -= 1

    # Result
    if "_" not in hidden_word:

        print("\n" + "=" * 55)
        print("CONGRATULATIONS!")
        print(f"You guessed the word: {secret_word.upper()}")
        print("=" * 55)

    else:

        print(hangman_stages[6])

        print("\n" + "=" * 55)
        print("GAME OVER!")
        print(f"The correct word was: {secret_word.upper()}")
        print("=" * 55)


def main():

    while True:

        play_game()

        choice = input("\nDo you want to play again? (yes/no): ").lower()

        if choice != "yes":
            print("\nThank you for playing Hangman!")
            break


main()