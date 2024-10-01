#S.A = 2(pi * r**2) + (pi * 2r * h)

radius = float(input("What is the radius of the cylinder?: "))
height = float(input("What is the height of the cylinder?: "))
pi = 3.14159265359

print(f"The surface area of the cylinder is: {2*(pi * radius**2) + (pi*2*radius*height)}")
