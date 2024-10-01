num1 = int(input("Enter your first number: "))
num2 = int(input("Enter your second number: "))
num3 = int(input("Enter your third number: "))

print("The sum of these numbers are " + str(num1+num2+num3))
print("The product of these numbers are " + str((num1*num2*num3)))
numsList = [num1, num2, num3]
print("The average of these numbers are " + str((num1+num2+num3)/3))
print("The maximum value of your inputs is " + str(max(numsList)))

