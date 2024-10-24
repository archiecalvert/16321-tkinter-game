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
        print(f"Lives remaining: {lives}")
        print(guess)
        character = ""
        print(f"Previous Guesses: {str(previous_guesses).replace("[", "").replace("]", "").replace("'", "")}")
        print()
        while (character == "" or not (ord(character.lower()) >= 97 and ord(character.lower()) <= 122)) or character in previous_guesses:
            character = input("Guess a character:   ").lower()
            if len(character) != 0: character = character[0]
        previous_guesses.append(character)
        broken_down_word = guess.split()
        position = 0
        for letter in word:
            if character == letter:
                broken_down_word[position] = character
                correct_guess = True
            position += 1
        guess = ""
        for letter in broken_down_word:
            guess += letter + " "
        if not correct_guess:
            lives -= 1
        if not guess.__contains__("_"):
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