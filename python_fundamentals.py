"""
This is a stub for COMP16321 Coursework 01.
Do not edit or delete any lines given in this file that are marked with a "(s)".
(you can move them to different lines as long as you do not change the overall structure)

Place your code below the comments marked "#Your code here" and before the pass for that method.

Each method is documented to explain what work is to be placed within it.

NOTE: You can create as many more methods as you need. However, you need to add 
self as a parameter of the new method and  to call it with the prefix self.name 

"""

class Basics:#(s)
    # ---Section 1 --- #

    #(Task 1.1)
    def read_file(self):#(s)
        """
            Read the contents of the text file paragraph.txt and return it as a single string.

            Returns: 
                str: The content of the text file as a single string
        """
        #Your code here
        
        #FINISHED AND TESTED
        file = open("paragraph.txt", "r")
        contents = file.read()
        file.close()
        return str(contents)
        pass#(s)
    
    # ---Section 2 --- #

    #(Task 2.1)
    def length_of_file(self, file_string):#(s)
        """
            Calculate the length of the text string from Task 1.1

            This method calculates the total number of characters in the provided text string,
            including letters, numbers, symbols, and whitespace, and returns the result as an integer.
        
            Parameters:
                file_string (str): The text string from Task 1.1

            Returns:
                int: The length of the text string, including all characters.
        """
        #Your code here
        
        #FINISHED
        length = int(len(file_string))
        return length
        pass#(s)

    #(Task 2.2)
    def lower_case_count(self, file_string):#(s)
        """
            Calculate the total number of lower case letters (i.e. a-z) in the text string from Task 1.1

            This method calculates the total number of lower case letters in the provided text string and returns the result as an integer
        
            Parameters:
                file_string (str): The text string from Task 1.1

            Returns:
                int: The count of lower case letters.
        """
        #Your code here
        
        #FINISHED
        count = 0
        for letter in file_string:
            if ord(letter) >= 97 and ord(letter) <= 123:
                count += 1
        return count
        pass#(s)

    #(Task 2.3)
    def upper_case_merge(self, file_string):#(s)
        """
            Find all upper case letters (i.e. A-Z) in the text string from task 1.1 and merge these into a single string

            This method finds all upper case letters and merges them into a singular string of upper case letters. E.g. "thIs Sentence OF a feW wordS" will return "ISOFWS"
        
            Parameters:
                file_string (str): The text string from Task 1.1

            Returns:
                str: The upper case letters as a single string
        """
        #Your code here
        #FINISHED
        new_string = ""
        for letter in file_string:
            if ord(letter) >= 65 and ord(letter) <= 90:
                new_string += letter
        return new_string
        pass#(s)

    #(Task 2.4)
    def digits_sum(self, file_string):#(s)
        """
            Sum all digits in the text string from task 1.1

            Find all digits in the text string and sum them together. Each digit must be treated as an individual digit. E.g. i.e. if there is a 1 then 23 then this will be treated as 1+2+3 and not 1+23 
        
            Parameters:
                file_string (str): The text string from Task 1.1

            Returns:
                int: The sum of all digits in the file
        """
        #Your code here
        #FINISHED
        sum = 0
        for character in file_string:
            if(ord(character) >= 48 and ord(character) <= 57):
                sum += int(character)
        return sum
        pass#(s)

    # ---Section 3 --- #

    #(Task 3.1)
    def specific_character(self, file_string, word, letter):#(s)
        """
            Reports the n'th letter in the m'th word of the paragraph as a string. If m'th word is not present in the dictionary file then return False

            For something to constitute a word it must appear in the dictionary.txt file, this comparison is case insensitive. You should remove additional punctuation such as a ' or , when determining if something is a word or not. E.g. "python's" would be read as "pythons" and that should be checked against the dictionary.
        
            Parameters:
                file_string (str): The text string from Task 1.1
                word (int): An integer denoting which word
                letter (int): An integer denoting which letter

            Returns:
                str: The letter in position 'letter' of 'word', if the input is valid
                bool: False if the input is invalid
        """
        #Your code here
        
        #NEED TO ADD VALIDATION OF M AND N
        
        #M and N are beginnning at 1
        file = open("dictionary.txt", "r")
        dictionary = file.read().split()
        file.close()
        m = word
        n = letter
        temp = file_string.split()
        words = []
        for item in temp:
            filtered = ""
            for character in item:
                if (ord(character.lower()) >= 97 and ord(character.lower()) <= 123) or character.isdigit():
                      filtered += character
            if filtered != "":
                words.append(filtered)
        if m <= len(words) and n <= len(words[m]) and words[m].lower() in dictionary:
            return words[m-1][n-1]
        else:
            return False
        pass#(s)

    #(Task 3.2)
    def word_display(self, file_string, length):#(s)
        """
            Returns a list of all words in the text string from task 1.1 which are of size 'length' or longer

            For something to constitute a word it must appear in the dictionary.txt file
        
            Parameters:
                file_string (str): The text string from Task 1.1
                length (int): An integer denoting the length of words to be counted

            Returns:
                arr[str]: A list of all words of size 'length' or longer as individual strings
        """
        #Your code here
        #ADD IN PUNCTUATION FILTERING
        file = open("dictionary.txt", "r")
        dictionary = file.read().split()
        words = []
        valid_words = []
        for word in file_string.split():
            filtered = ""
            for character in word:
                if(ord(character.lower()) >= 97 and ord(character.lower()) <= 123):
                    filtered+=character
            if word != "":
                words.append(filtered)
        for word in words:
            if(len(word) >= length and word in dictionary):
                valid_words.append(word)
        return valid_words
        
        
        pass#(s)

    #(Task 3.3)
    def letter_count(self, file_string, letters):#(s)
        """
            Returns a count of all letters (i.e. a-z) irrespective of case, ignoring those specified.

            Specified letters are provided in the letters parameter.
        
            Parameters:
                file_string (str): The text string from Task 1.1
                letters (arr[str]): An array of strings denoting which letters to not count

            Returns:
                int: The count of all letters ignoring those specified 
        """
        #does having a letter in the list exluce the other case too?
        #Your code here
        count = 0
        lowered_letters = []
        for letter in letters:
            lowered_letters += letter.lower()
            
        for letter in file_string:
            if letter.lower() not in lowered_letters and (ord(letter.lower()) >= 97 and ord(letter.lower()) <= 122):
                count += 1
        return count
        pass#(s)

    #(Task 3.4)
    def find_replace(self, file_string, old_substring, new_substring):#(s)
        """
            Find all occurrences of a substring and replace then with the provided new substring

            Directly replace the old substring with the new one with no further changes and return the whole text. If there are no occurrences of the substring then nothing will be replaced.
        
            Parameters:
                file_string (str): The text string from Task 1.1
                old_substring (str): The substring which is to be replaced
                new_substring (str): The substring which is used in the place of the removed substring

            Returns:
                str: The contents of the text as a single string
        """
        #Your code here
        new_string = file_string.replace(old_substring, new_substring)
        return new_string
        pass#(s)


if __name__ == '__main__':#(s)
    #You can place any ad-hoc testing here
    my_instance = Basics()
    test = my_instance.read_file()
    print("TEST 1: READFILE")
    print(my_instance.read_file())
    print("TEST 2: LENGTH OF FILE")
    print(my_instance.length_of_file(test))
    print("TEST 3: LOWER CASE COUNT")
    print(my_instance.lower_case_count(test))
    print("TEST 4: UPPER CASE MERGE")
    print(my_instance.upper_case_merge(test))
    print("TEST 5: DIGIT COUNT")
    print(my_instance.digits_sum(test))
    print("TEST 6: SPECIFIC CHARACTER")
    print(my_instance.specific_character(test, 10, 2))
    print("TEST 7: WORD DISPLAY")
    print(my_instance.word_display(test, 5))
    print("TEST 8: LETTER COUNT")
    leave = ['', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
    print(my_instance.letter_count(test, leave))
    print("TEST 9: FIND REPLACE")
    print(my_instance.find_replace(test, "Python", "CSharp")) 
    

    pass#(s)