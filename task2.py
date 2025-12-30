import math
number = int(input("Enter a number: "))

if number < 0:
    print("Cannot compute square root of a negative number.")
else:
    square_root = math.sqrt(number)
    print(f"The square root of {number} is {square_root}")

if number > 0:
    logarithm = math.log(number)
    print(f"The natural logarithm of {number} is {logarithm}")
else:
    print("Logarithm is not defined for non-positive numbers.")

sine_value = math.sin(number)
print(f"The sine of {number} (in radians) is {sine_value}")