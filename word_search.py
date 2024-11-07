import random

def categorise_words(words_list):
    words_dict = dict()

    for word in words_list:
        if len(word) not in list(words_dict.keys()):
            words_dict.update({len(word) : [word]})
        else:
            prev = list(words_dict.get(len(word)))
            prev.append(word)
            words_dict.update({len(word) : prev})
    return words_dict

def display_categorised_words(dictionary):
    for value in dictionary:
        print("Words of length " + str(value) + " are:")
        print(dictionary[value])

def generate_grid(dimension, words_list):
    grid = [["_" for _ in range(dimension)] for _ in range(dimension)]
    def place_word(word, grid):
        placed = False
        new_grid = grid
        
        while not placed:
            offset_X = random.randint(0, dimension - len(word))
            offset_Y = random.randint(0, dimension - len(word))
            reversed = bool(random.randint(0, 1))
            direction = random.randint(0, 3)
            #FOR HORIZONTAL WORDS
            if(direction == 0):
                for r in range(offset_X,len(grid)):
                    for c in range(offset_Y, len(grid[0]) - len(word) - 1):
                        valid = True
                        for i in range(0, len(word)):
                            if(grid[r][c+i] != "_"):
                                valid = False
                                
                        if(valid):
                            for i in range(0, len(word)):
                                if reversed: new_grid[r][c + i] = word[len(word) - i - 1]
                                else: new_grid[r][c + i] = word[i]
                            return new_grid
            #VERTICAL WORDS
            elif(direction == 1):
                for r in range(offset_X, len(grid)):
                    for c in range(offset_Y, len(grid[0]) - len(word) - 1):
                        valid = True
                        for i in range(0, len(word)):
                            if(grid[r+i][c] != "_"):
                                valid = False
                                
                        if(valid):
                            for i in range(0, len(word)):
                                if reversed: new_grid[r + i][c] = word[len(word) - i - 1]
                                else: new_grid[r + i][c] = word[i]
                            return new_grid
            #DIAGONAL WORDS 1
            elif(direction == 2):
                for r in range(offset_X, len(grid) - len(word) - 1):
                    for c in range(offset_Y, len(grid[0]) - len(word) - 1):
                        valid = True
                        for i in range(0, len(word)):
                            if(grid[r+i][c + i] != "_"):
                                valid = False
                                
                        if(valid):
                            for i in range(0, len(word)):
                                if reversed: new_grid[r + i][c + i] = word[len(word) - i - 1]
                                else: new_grid[r + i][c + i] = word[i]
                            return new_grid
            #DIAGONAL WORDS 2
            elif(direction == 3):
                offset_X = random.randint(len(word), dimension - len(word) - 1)
                offset_Y = random.randint(len(word), dimension - len(word) - 1)
                for r in range(offset_X, len(grid[0]) - len(word) - 1):
                    print(r)
                    for c in range(offset_Y, len(grid[0]) - len(word) - 1):
                        valid = True
                        for i in range(0, len(word)):
                            if(grid[r-i][c + i] != "_"):
                                valid = False
                                
                        if(valid):
                            for i in range(0, len(word)):
                                new_grid[r-i][c + i] = word[i]
                                if reversed: new_grid[r-i][c + i] = word[len(word) - i - 1]
                                else: new_grid[r-i][c + i] = word[i]
                            return new_grid
        return new_grid
    for word in words_list:
        grid = place_word(word[0].upper(), grid)
    return grid
    for r in range(len(grid)):
        for c in range(len(grid)):
            if(grid[r][c] == "_"):
                grid[r][c] = random.choice(list("ABCDEFGHIJKLMNOPQRSTUVWXYZ"))
    return grid   
          

def format_grid(grid):
    return "  " + str(grid).replace("]", "\n").replace("[", "").replace(",", " ").replace("'", "")
 
                
            
def task1():
    IsBreak = False
    inputs = []
    while not IsBreak:
        inputs.append(input("Enter a word: "))
        choice = input("Do you want to continue? (Y/N): ")
        if(choice.lower() == 'n'):
            IsBreak = True
            break
    dictionary = categorise_words(inputs)
    display_categorised_words(dictionary)
    return dictionary
    
def task2():
    #wordsDict = task1()
    dimension = 17
    dict = task1()
    words = dict.values()
    grid = generate_grid(dimension, words)
    print(format_grid(grid))
    
    pass
    
task2()
            
        