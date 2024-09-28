def scientific_notation(number):
    newNum = number
    exponent = 0
    sign = ""
    #counts the number of digits to help remove floating point error
    digitCount = int(len(str(number).replace("-", "").replace(".", "")))
    if(newNum < 0):
        sign = "-"
        newNum = -newNum
        number = newNum
    if(number>10):
        while(newNum>=10):
            newNum /= 10
            exponent += 1
    else:
        if(number!=0):
            while(newNum<1):
                newNum*=10
                exponent -= 1
    return sign + str(round(newNum, digitCount-1)) + "x10^" + str(exponent)

num = float(input("Enter a number which is a float: "))
print("Your number rounded to 2 d.p is: " + str(round(num, 2)))
print("Your number in scientific notation is: " + scientific_notation(num))
print("Your number as a percentage is: " + str(num*100) + "%")

