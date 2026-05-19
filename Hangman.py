import random

words = ["python", "dotnet", "computer", "game", "hangman", "student"]

hangman_art ={
    6: """
     +---+
     |   |
         |
         |
         |
         |
    =========""",
    5: """
     +---+
     |   |
     O   |
         |
         |
         |
    =========""",
    4: """
     +---+
     |   |
     O   |
     |   |
         |
         |
    =========""",
    3: """
     +---+
     |   |
     O   |
    /|   |
         |
         |
    =========""",
    2: """
     +---+
     |   |
     O   |
    /|\  |
         |
         |
    =========""",
    1: """
     +---+
     |   |
     O   |
    /|\  |
    /    |
         |
    =========""",
    0: """
     +---+
     |   |
     O   |
    /|\  |
    / \  |
         |
    ========="""
}

def Show(word, guessed_letters):
    display_word = ""
    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "
    return display_word.strip()

def hangman_game():
    word = random.choice(words)
    guessed_letters = set()
    attempts = 6

    print("*" * 40)
    print("     Welcome to Hangman!")
    print("*" * 40)
    print(hangman_art[attempts])
    print(Show(word, guessed_letters))

    while attempts > 0:
        guess = input("\n Guess a letter: ").lower()

        # Input validation
        if len(guess) != 1 or not guess.isalpha():
            print(" Please enter a single letter only.")
            continue

        if guess in guessed_letters:
            print(" You already guessed that letter. Try again.")
            continue

        guessed_letters.add(guess)

        if guess in word:
            print(" Good guess!")
        else:
            attempts -= 1
            print(f" Wrong guess! You have {attempts} attempts left.")

        print(hangman_art[attempts])
        print(Show(word, guessed_letters))

        if all(letter in guessed_letters for letter in word):
            print(f"\n Congratulations! You guessed the word: {word}")
            break
    else:
        print(f"\n Game Over! The word was: {word}")

  
    play_again = input("\n Play again? (yes/no): ").lower()
    if play_again == "yes":
        hangman_game()
    else:
        print("Thanks for playing! Bye bye ")

hangman_game()