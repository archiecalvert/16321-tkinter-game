def encrypt(string, shift):
	outputString = ""
	for char in string:
		outputString += chr(ord(char) + shift)
	return outputString

def decrypt(string, shift):
	return encrypt(string, -shift)
input = "EbiilTloia"
print(decrypt(input, -3))