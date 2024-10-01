day = "Beautiful"
print(day[1]) #prints "e" as the first character "B" is stored in index 0 rather than 1

day = "Beautiful"
print(day[0:5]) #prints "Beaut" as the colon is the range operator and will print the characters 0 to 5

day = "Beautiful"
print(day[-3]) #prints "f" as it is the third character from the end (negative indexing has been used)
print(day[-3:]) #prints "ful" as negative indexing and the range operator has been used
print(day[-5:3]) #prints nothing as the right value to the colon is larger
print(day[-5:-3]) #prints "ti" as it goes from the 5th from the last, to the third