#F = (C * 9/5) + 32

def celcius_to_fahrenheit(temperature):
    return ((temperature * 9/5) + 32)

tempC = float(input("Enter a temperature in degrees Celcius: "))
tempF = celcius_to_fahrenheit(tempC)

print(f"That temperature in fahrenheit = {tempF}")