#operand1 = input("Input a number: ")
#print("You entered " + operand1) #prints the user input, but it necessarily doesnt have to be a number as asked

num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))

print(f"Sum: {num1} + {num2} = {num1+num2}")
print(f"Product: {num1} x {num2} = {num1*num2}")
print(f"Ratio: {num1}/{num2} = {num1/num2}")
print(f"Modulus: {num1} mod {num2} = {num1 % num2}")
print(f"Exponentation: {num1}^{num2} = {num1**num2}")
