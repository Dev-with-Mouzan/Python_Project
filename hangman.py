import random

def hangman():
    words = ["python", "programming", "computer", "algorithm", "database", "network"]
    word = random.choice(words)
    guessed = set()
    tries = 6
    
    print("Welcome to Hangman!")
    
    while tries > 0:
        display_word = "".join([c if c in guessed else "_" for c in word])
        print(f"\nWord: {display_word}")
        print(f"Lives left: {tries}")
        
        if "_" not in display_word:
            print("Congratulations! You guessed the word.")
            break
            
        guess = input("Guess a letter: ").lower()
        
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter.")
            continue
            
        if guess in guessed:
            print("You already guessed that letter.")
            continue
            
        guessed.add(guess)
        
        if guess not in word:
            tries -= 1
            print("Wrong guess!")
            
    if tries == 0:
        print(f"\nGame Over! The word was {word}")

if __name__ == "__main__":
    hangman()
