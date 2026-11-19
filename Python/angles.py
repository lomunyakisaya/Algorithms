
import math

print("This program calculates the angles of a triangle given its sides.")


a = float(input("Enter the value of a: "))
b = float(input("Enter the value of b: "))
c = float(input("Enter the value of c: "))

c = math.degrees(math.acos((a**2 + b**2 - c**2) / (2 * a * b)))
print(f"The angle opposite side c is: {c:.2f} degrees")