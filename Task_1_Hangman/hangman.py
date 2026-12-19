import random
import os
import time

# -----------------------------------
# DATHEON - PREMIUM HANGMAN GAME
# -----------------------------------

WORDS = {
    "Technology": [
        "python", "algorithm", "database", "computer",
        "software", "artificial", "developer", "network"
    ],
    "Science": [
        "gravity", "molecule", "planet", "electricity",
        "chemistry", "telescope", "universe"
    ],
    "Nature": [
        "mountain", "rainbow", "butterfly", "elephant",
        "forest", "ocean", "volcano"
    ],
    "General": [
        "adventure", "mystery", "journey", "champion",
        "knowledge", "puzzle", "treasure"
    ]
}

HANGMAN_STAGES = [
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

MAX_ATTEMPTS = 6

def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")

def choose_word():
    category = random.choice(list(WORDS.keys()))
    word = random.choice(WORDS[category])
    return category, word

def display_game(guessed_word, guessed_letters, wrong_guesses, score):
    clear_screen()

    print("=" * 48)
    print("          DATHEON HANGMAN CHALLENGE")
    print("=" * 48)

    print(HANGMAN_STAGES[wrong_guesses])

    print(f"\nCategory       : {category_name}")
    print(f"Word           : {' '.join(guessed_word)}")
    print(f"Wrong attempts : {wrong_guesses}/{MAX_ATTEMPTS}")
    print(f"Remaining lives: {MAX_ATTEMPTS - wrong_guesses}")
    print(f"Current score  : {score}")

    print("\nGuessed letters:", " ".join(sorted(guessed_letters)) or "None")
    print("-" * 48)

def play_game():
    global category_name

    category_name, secret_word = choose_word()

    guessed_letters = set()
    correct_letters = set()
    wrong_guesses = 0
    score = 0
    hint_used = False

    guessed_word = ["_" for _ in secret_word]

    while wrong_guesses < MAX_ATTEMPTS and "_" in guessed_word:

        display_game(
            guessed_word,
            guessed_letters,
            wrong_guesses,
            score
        )

        print("\nOptions: Enter a letter | Type HINT for a hint")

        guess = input("\nYour guess: ").strip().lower()

        if guess == "hint":
            if hint_used:
                print("You have already used your hint!")
            else:
                hint = random.choice(
                    [letter for letter in secret_word
                     if letter not in correct_letters]
                )
                print(f"Hint: The word contains the letter '{hint}'.")
                hint_used = True
            input("\nPress Enter to continue...")
            continue

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter only one alphabet letter!")
            input("\nPress Enter to continue...")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter. Try another!")
            input("\nPress Enter to continue...")
            continue

        guessed_letters.add(guess)

        if guess in secret_word:
            correct_letters.add(guess)
            score += 10

            for index, letter in enumerate(secret_word):
                if letter == guess:
                    guessed_word[index] = guess

            print("Excellent! Correct guess!")
        else:
            wrong_guesses += 1
            score = max(0, score - 5)
            print("Oops! Incorrect guess.")

        time.sleep(1)

    clear_screen()
    print("=" * 48)
    print("             GAME RESULTS")
    print("=" * 48)
    print(HANGMAN_STAGES[wrong_guesses])

    if "_" not in guessed_word:
        print("\nCONGRATULATIONS! YOU WON!")
        print(f"Secret word: {secret_word}")
        print(f"Final score: {score}")
    else:
        print("\nGAME OVER! BETTER LUCK NEXT TIME!")
        print(f"The correct word was: {secret_word}")
        print(f"Final score: {score}")

    print("=" * 48)

def main():
    while True:
        clear_screen()

        print("=" * 48)
        print("       WELCOME TO DATHEON HANGMAN")
        print("=" * 48)
        print("\n1. Start Game")
        print("2. Exit")

        choice = input("\nSelect an option: ").strip()

        if choice == "1":
            play_game()
            input("\nPress Enter to return to menu...")
        elif choice == "2":
            print("\nThank you for playing!")
            break
        else:
            print("\nInvalid choice. Please select 1 or 2.")
            time.sleep(1)

if __name__ == "__main__":
    main()