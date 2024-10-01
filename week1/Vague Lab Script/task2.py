#they are stored as strings. eg.

#redLight = "on"

#print(type(redLight)) #returns str = string
def convert_to_state(num):
    if(num==1):
        return "on"
    elif(num==0):
        return "off"
    else:
        return "invalid"

def printState():
    print("Red Light is " + convert_to_state(redLight))
    print("Yellow Light is " + convert_to_state(yellowLight))
    print("Green Light is " + convert_to_state(greenLight))

redLight = 1
yellowLight = 0
greenLight = 0
printState()
