import random

def play_hangman():
    words = ["python", "hangman", "computer", "engineer", "college"]
    word = random.choice(words)

    guessed_letters = []
    incorrect_guesses = 0
    max_incorrect = 6

    print("Welcome to Hangman!")
    print("Try to guess the word. You have", max_incorrect, "incorrect guesses allowed.\n")

    while incorrect_guesses < max_incorrect:
        # Build the display word with guessed letters revealed
        display_word = ""
        for letter in word:
            if letter in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "

        print("Word:", display_word)
        print("Incorrect guesses left:", max_incorrect - incorrect_guesses)
        print("Guessed letters:", guessed_letters)

        # Check win condition
        if "_" not in display_word:
            print("\nCongratulations! You guessed the word:", word)
            break

        guess = input("Guess a letter: ").lower()

        # Input validation
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single valid letter.\n")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter. Try again.\n")
            continue

        guessed_letters.append(guess)

        if guess in word:
            print("Good guess!\n")
        else:
            incorrect_guesses += 1
            print("Wrong guess!\n")

    else:
        print("\nGame over! You ran out of guesses.")
        print("The word was:", word)


if __name__ == "__main__":
    play_hangman()
