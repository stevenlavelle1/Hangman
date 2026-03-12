import random

HANGMAN_PICS = [
    """
    +---+      
    |   |      
    |   O      
    |  /|\     
    |  / \    
    |          
    ===========
    """,
    """
    +---+      
    |   |      
    |   O      
    |  /|\    
    |  /       
    |          
    ===========
    """,
    """
    +---+      
    |   |      
    |   O      
    |  /|\   
    |          
    |          
    ===========
    """,
    """
    +---+      
    |   |      
    |   O      
    |  /|      
    |          
    |          
    ===========
    """,
    """
    +---+      
    |   |      
    |   O      
    |   |      
    |          
    |          
    ===========
    """,
    """
    +---+      
    |   |      
    |   O      
    |          
    |          
    |          
    ===========
    """,
    """
    +---+      
    |   |      
    |          
    |          
    |          
    |          
    ===========
    """
]
def hangman():
    words = ['python', 'hangman', 'programming', 'challenge', 'developer', 'java', 'house', 'computer', 'science', 'algorithm', 'dog', 'cat', 'elephant']
    secret_word = random.choice(words)

    lives = 6
    guessed_letters = set()
    display = ['_'] * len(secret_word)

    print("----HANGMAN----")

    while lives > 0 and '_' in display:
        print("\nWord:", " ".join(display))
        print("Lives left:", lives)
        print(HANGMAN_PICS[lives])
        guess = input("Guess a letter or word: ").lower()

        if len(guess) > 1:
            if guess == secret_word:
                display = list(secret_word)
                print("Correct!")
            else:
                lives -= 1
                print("Wrong!")
            continue

        if guess in guessed_letters:
            print("You already guessed that!")
            continue

        guessed_letters.add(guess)

        if guess in secret_word:
            for i, letter in enumerate(secret_word):
                if letter == guess:
                    display[i] = guess
            print("Correct!")
        else:
            lives -= 1
            print("Wrong!")

    if '_' not in display:
        print("\nYou guessed the word:", secret_word) 
    else:
        print(HANGMAN_PICS[lives])   
        print("\nGame Over! The word was:", secret_word)

hangman()