import random

words = {
    "library": "A place where students borrow books",
    "python": "A programming language",
    "canteen": "A place where students buy food",
    "project": "A major academic assignment",
    "college": "A place of higher education",
    "network": "Connected computers",
    "student": "A person who studies"
}

def play_game():
    print("\n=== CAMPUS MYSTERY ===")
    print("Your student ID is locked! Guess the secret word.")
    word = random.choice(list(words))
    guessed = set()
    attempts = 6
    score = 100
    hint_used = False
    print("Clue:", words[word])

    while attempts > 0:
        display = " ".join(letter if letter in guessed else "_" for letter in word)
        print("\nSecret word:", display)
        print("Attempts left:", attempts, "| Score:", score)

        if all(letter in guessed for letter in word):
            print("Mystery solved! The word was:", word)
            return

        guess = input("Enter a letter or type hint: ").lower().strip()
        if guess == "hint":
            if hint_used:
                print("Hint already used.")
            else:
                print("Hint: First letter is", word[0])
                score -= 10
                hint_used = True
            continue
        if len(guess) != 1 or guess not in "abcdefghijklmnopqrstuvwxyz":
            print("Enter one English letter.")
            continue
        if guess in guessed:
            print("Already guessed.")
            continue
        guessed.add(guess)
        if guess in word:
            print("Correct!")
        else:
            attempts -= 1
            score -= 15
            print("Wrong guess!")

    print("Game over! The word was:", word)

while True:
    play_game()
    if input("Play again? (yes/no): ").lower().strip() != "yes":
        print("Thanks for playing!")
        break
