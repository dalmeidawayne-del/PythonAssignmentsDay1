

# WAP in python to accept two number from user and print all Arithmetic Operation
# To Accept any t two numbers from the user
num1 = float(input("Enter  The first number: "))
num2 = float(input("Enter The second number: "))

 #To carry out the main Arithmatic Operations

# Assume num1 and num2 are already defined

# Addition
add = num1 + num2
print(f"The Addition of the two numbers is: {add}")

# Subtraction
sub = num1 - num2
print(f"The Subtraction of the two numbers is: {sub}")

# Multiplication
mul = num1 * num2
print(f"The Multiplication of the two numbers is: {mul}")

# Division (Check for zero first)
if num2 != 0:
    div = num1 / num2
    print(f"The Division of the two numbers is: {div}")
else:
    print("The Division of the two numbers is not valid (Cannot divide by zero)")
