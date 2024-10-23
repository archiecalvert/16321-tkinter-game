import random
words_bank = open("dictionary.txt", "r").read().split()
lives = 10
word = words_bank[random.randint(0, len(words_bank) - 1)]
guess = ""
for i in range(len(word)):
    guess += "_ "

print(f"{guess} {word}")
while lives > 0:
    print(guess)
    character = ""
    while character == "" or not (ord(character.lower()) >= 97 and ord(character.lower()) <= 122):
        character = input("Guess a character:   ")
    
    broken_down_word = guess.split()
    position = 0
    for letter in word:
        if character == letter:
            broken_down_word[position] = character
        position += 1
    guess = ""
    for letter in broken_down_word:
        guess += letter + " "
    