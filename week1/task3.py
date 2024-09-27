sentence = input("Enter a sentence: ")

#counting number of words section
wordList = sentence.split(" ")
print("The number of words in that sentence is " + str(len(wordList)))

#creating the reversed sentence section
reversedSentence = ""
for i in range(len(wordList)):
    reversedSentence += wordList[len(wordList) - i - 1] + " "
print(reversedSentence)

#converting to uppercase section
print(sentence.upper())

#replacing vowels section
vowels = ['a', 'e', 'i', 'o', 'u']
asteriskSentence = sentence
for i in range(len(vowels)):
    asteriskSentence = asteriskSentence.replace(vowels[i], "*").replace(vowels[i].upper(), "*")
print(asteriskSentence)







