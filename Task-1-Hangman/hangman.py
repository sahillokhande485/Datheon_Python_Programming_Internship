
import random
from pathlib import Path


# ==========================================
# HANGMAN GAME
# ==========================================

MAX_ATTEMPTS = 6

WORDS_FILE = Path(__file__).with_name("words.txt")


# ==========================================
# ASCII HANGMAN STAGES
# ==========================================

HANGMAN_ART = [
    """
       +---+
           |
           |
           |
          ===
    """,
    """
       +---+
       O   |
           |
           |
          ===
    """,
    """
       +---+
       O   |
       |   |
           |
          ===
    """,
    """
       +---+
       O   |
      /|   |
           |
          ===
    """,
    """
       +---+
       O   |
      /|\\  |
           |
          ===
    """,
    """
       +---+
       O   |
      /|\\  |
      /    |
          ===
    """,
    """
       +---+
       O   |
      /|\\  |
      / \\  |
          ===
    """
]


# ==========================================
# LOAD WORDS FROM TEXT FILE
# ==========================================

def load_words():

    try:
        with open(WORDS_FILE, "r", encoding="utf-8") as file:

            words = [
                line.strip().lower()
                for line in file
                if line.strip().isalpha()
            ]

        if not words:
            print("Error: No valid words found in words.txt.")
            return []

        return words

    except FileNotFoundError:
        print("Error: words.txt file not found!")
        print("Please place words.txt in the project folder.")
        return []

    except OSError as error:
        print("Unable to read words.txt:", error)
        return []


# ==========================================
# DISPLAY HIDDEN WORD
# ==========================================

def display_word(word, guessed_letters):

    return " ".join(
        letter.upper() if letter in guessed_letters else "_"
        for letter in word
    )


# ==========================================
# DISPLAY GAME STATUS
# ==========================================

def display_game(word, guessed_letters, attempts):

    mistakes = MAX_ATTEMPTS - attempts

    print(HANGMAN_ART[mistakes])

    print("Word:", display_word(word, guessed_letters))

    print("Guessed letters:",
          ", ".join(sorted(guessed_letters))
          if guessed_letters else "None")

    print("Attempts remaining:", attempts)


# ==========================================
# MAIN GAME FUNCTION
# ==========================================

def play_game(words):

    word = random.choice(words)

    guessed_letters = set()

    attempts = MAX_ATTEMPTS

    print("\n================================")
    print("       WELCOME TO HANGMAN")
    print("================================")
    print("Guess the hidden word letter by letter.")
    print("You have exactly 6 incorrect attempts.")

    while attempts > 0:

        display_game(word, guessed_letters, attempts)

        # Check whether all letters are guessed
        if all(letter in guessed_letters for letter in word):

            print("\n================================")
            print("       CONGRATULATIONS!")
            print("          YOU WON!")
            print("================================")
            print("Correct word:", word.upper())

            return True

        guess = input("\nEnter a letter: ").strip().lower()

        # Validate user input
        if len(guess) != 1 or not guess.isalpha():

            print("Invalid input! Enter only one alphabet letter.")
            continue

        # Prevent duplicate guesses
        if guess in guessed_letters:

            print("You already guessed this letter!")
            continue

        # Store guessed letter
        guessed_letters.add(guess)

        # Check whether letter exists in word
        if guess in word:

            print("Correct guess!")

        else:

            attempts -= 1
            print("Incorrect guess!")

    # Display final Hangman stage
    display_game(word, guessed_letters, attempts)

    print("\n================================")
    print("          GAME OVER!")
    print("          YOU LOST!")
    print("================================")
    print("The correct word was:", word.upper())

    return False


# ==========================================
# GAME REPLAY FUNCTION
# ==========================================

def main():

    words = load_words()

    if not words:
        return

    while True:

        play_game(words)

        choice = input(
            "\nDo you want to play again? (yes/no): "
        ).strip().lower()

        if choice not in ("yes", "y"):

            print("\nThank you for playing Hangman!")
            print("Have a great day!")

            break


# ==========================================
# PROGRAM EXECUTION
# ==========================================

if __name__ == "__main__":

    main()
