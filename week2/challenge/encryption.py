def encrypt(string, shift):
	outputString = ""
	for char in string:
		outputString += chr(ord(char) + shift)
	return outputString

input = "Hello World!"
print(encrypt(input, 3))