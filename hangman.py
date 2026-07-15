import requests
import random

# ==========================
# Hangman Visual Stages
# ==========================
HANGMAN_PICS = [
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

# ==========================
# Fallback Words
# ==========================
FALLBACK_WORDS = {
    "easy": [
        "apple", "house", "chair", "table", "bread",
        "green", "water", "river", "plant", "happy"
    ],

    "medium": [
        "computer", "elephant", "football", "mountain",
        "internet", "language", "hospital", "triangle",
        "building", "calendar"
    ],

    "hard": [
        "encyclopedia",
        "extraordinary",
        "characteristic",
        "communication",
        "international",
        "responsibility",
        "environmental",
        "transportation",
        "configuration",
        "architecture"
    ]
}


# ==========================
# Fetch Random Word from API
# ==========================
def get_random_word(min_len, max_len):

    url = f"https://random-word-api.herokuapp.com/word?number=1&length={random.randint(min_len,max_len)}"

    try:
        response = requests.get(url, timeout=5)

        if response.status_code == 200:
            word = response.json()[0].lower()

            if word.isalpha():
                return word

    except:
        pass

    # If API fails use fallback words
    if min_len <= 6:
        return random.choice(FALLBACK_WORDS["easy"])

    elif min_len <= 9:
        return random.choice(FALLBACK_WORDS["medium"])

    else:
        return random.choice(FALLBACK_WORDS["hard"])


# ==========================
# Difficulty Selection
# ==========================
def choose_difficulty():

    while True:

        print("\nSelect Difficulty")
        print("1. Easy")
        print("2. Medium")
        print("3. Hard")

        choice = input("Enter choice (1-3): ")

        if choice == "1":
            return "Easy", 4, 6

        elif choice == "2":
            return "Medium", 7, 9

        elif choice == "3":
            return "Hard", 10, 15

        else:
            print("Invalid choice!\n")


# ==========================
# Hangman Game
# ==========================
def play_game():

    print("=" * 45)
    print("WELCOME TO ADVANCED HANGMAN")
    print("=" * 45)

    difficulty, minimum, maximum = choose_difficulty()

    print(f"\nDifficulty Selected: {difficulty}")

    word = get_random_word(minimum, maximum)

    guessed_letters = []

    attempts = 6

    display = ["_"] * len(word)

    while attempts > 0:

        print(HANGMAN_PICS[6 - attempts])

        print("\nWord :", " ".join(display))

        print("Guessed Letters:",
              " ".join(sorted(guessed_letters))
              if guessed_letters else "None")

        print("Remaining Attempts:", attempts)

        guess = input("\nGuess a letter: ").lower().strip()

        if len(guess) != 1 or not guess.isalpha():
            print("Enter only one alphabet letter.")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter.")
            continue

        guessed_letters.append(guess)

        if guess in word:

            print("Correct!")

            for index in range(len(word)):
                if word[index] == guess:
                    display[index] = guess

        else:

            print("Wrong!")

            attempts -= 1

        if "_" not in display:

            print("\nCongratulations!")

            print("You guessed the word:", word)

            break

    else:

        print(HANGMAN_PICS[6])

        print("\nGame Over!")

        print("The word was:", word)


# ==========================
# Main Program
# ==========================
while True:

    play_game()

    again = input("\nPlay Again? (y/n): ").lower()

    if again != "y":
        print("\nThank you for playing!")
        break