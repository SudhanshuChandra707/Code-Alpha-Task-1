import random

WORDS = ["python", "banana", "guitar", "window", "rocket"]
MAX_WRONG = 6


def show_progress(word, guessed):
    """Return the word with unguessed letters hidden, e.g. 'p _ t h _ n'."""
    return " ".join(letter if letter in guessed else "_" for letter in word)


def play():
    word = random.choice(WORDS)
    guessed = []   # every letter the player has tried
    wrong = 0

    print("=== HANGMAN ===")
    print(f"Guess the {len(word)}-letter word. You can miss {MAX_WRONG} times.\n")

    while wrong < MAX_WRONG:
        print(show_progress(word, guessed))
        print(f"Wrong guesses left: {MAX_WRONG - wrong}")
        print(f"Guessed so far: {' '.join(sorted(guessed)) or '-'}")

        guess = input("Enter a letter: ").strip().lower()

        # Validate input
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter.\n")
            continue
        if guess in guessed:
            print("You already guessed that letter.\n")
            continue

        guessed.append(guess)

        if guess in word:
            print("Good guess!\n")
        else:
            wrong += 1
            print("Nope, that's not in the word.\n")

        # Win check: every letter in the word has been guessed
        if all(letter in guessed for letter in word):
            print(show_progress(word, guessed))
            print(f"You win! The word was '{word}'.")
            return

    print(f"Game over! The word was '{word}'.")


def main():
    while True:
        play()
        again = input("\nPlay again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing!")
            break
        print()


if __name__ == "__main__":
    main()
