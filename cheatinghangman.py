import random
import os
clear = lambda: os.system("clear")
words_bank = open("dictionary.txt", "r").read().split()

def game():
    words_bank = open("dictionary.txt", "r").read().split()
    word = words_bank[random.randint(0, len(words_bank) -1)]
    words_bank.remove(word)
    previous_guesses = []
    lives = 10
    length = len(word)
    current_state = ""
    for char in word:
        current_state += "_ "
    while lives > 0:
        clear()
        print(f"Lives remaining: {lives}")
        print(current_state)
        print(f"Previous Guesses: {str(previous_guesses).replace("[", "").replace("]", "").replace("'", "")}")

        character = ""
        while character == "" or not character.isalpha():
            character = input("Enter a character").lower()
            if character != "": character = character[0]
        
        print("Not quite!")
        lives -= 1
        previous_guesses.append(character)
        if character in word:
            new_valid = False
            while not new_valid:
                new_valid = True
                word = words_bank[random.randint(0, len(words_bank) -1)]
                if len(word) == length:
                    for char in previous_guesses:
                        if char in word:
                            new_valid = False
                else:
                    new_valid = False
    print(f"You lose! The word was \"{word}\"")      
        
        
        
    
game()