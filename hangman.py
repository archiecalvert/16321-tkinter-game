import random
import os
clear = lambda: os.system("clear")
words_bank = open("dictionary.txt", "r").read().split()
def main_game():
    lives = 10
    won = False
    difficulty = ""
    while difficulty!="easy" and difficulty != "medium" and difficulty != "hard":
        difficulty=input("Enter a difficulty (easy, medium, hard):  ").lower()
    difficulty_lengths = {"easy": 5,
                            "medium": 7,
                            "hard": 9}

    word = ""
    word_valid = False
    while not word_valid:
        word = words_bank[random.randint(0, len(words_bank) - 1)]
        if(difficulty == "hard"):
            if len(word) >= difficulty_lengths[difficulty]:
                word_valid = True
        else:
            if len(word) >= difficulty_lengths[difficulty] and len(word) < difficulty_lengths[difficulty] + 2:
                word_valid = True

    guess = ""
    previous_guesses = []
    for i in range(len(word)):
        guess += "_ "
    print(f"{word}")
    while lives > 0 and not won:
        
        correct_guess = False
        clear()
        print(word)
        print(f"Lives remaining: {lives}")
        print(guess)
        character = ""
        print(f"Previous Guesses: {str(previous_guesses).replace("[", "").replace("]", "").replace("'", "")}")
        print()
        guess_is_valid = False
        while not guess_is_valid:
            temp = ""
            character = input("Guess a character/phrase:   ").lower()
            guess_is_valid = True
            for char in character:
                if char.isdigit(): 
                    guess_is_valid = False
                else:
                    if char in character:
                        if not(char in previous_guesses):
                            temp += char
                            guess_is_valid = True
            character = temp
        for char in character:
            previous_guesses.append(char)
        broken_down_word = guess.split()
        counted = []
        invalid_count = 0
        for char in character:
            
            position = 0
            for letter in word:
                if char == letter:
                    broken_down_word[position] = char
                    correct_guess = True
                position += 1

            if char not in counted: 
                if char not in word:
                    counted.append(char)
                    invalid_count += 1
        guess = ""
        for letter in broken_down_word:
            guess += letter + " "

        lives -= invalid_count
        if not guess.__contains__("_") and lives > 0:
            won = True
            

    if(not won):
        print(f"You Lose! The correct answer was \"{word}\"")
    else:
        print(f"Congradulations! You Won, the word was \"{word}\"!")


in_game = True

while in_game:
    main_game()
    response = ""
    while response != "yes" and response != "no":
        response = input("Would you like to play again? (yes/no):   ").lower()
    if response == "no":
        in_game = False