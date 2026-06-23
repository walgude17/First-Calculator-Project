print("========================================")
print("        WELCOME TO CALCULATOR           ")
print("========================================")


import math

print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")
print("5. Power")
print("6. Square Root")
print("7. Percentage")

choice = int(input("Enter your choice: "))

if choice == 1:
    a= float(input("Enter first number:"))
    b= float(input("Enter second number:" ))
    print("Answer =",a + b)

elif choice == 2:
    a= float(input("Enter first number: "))
    b= float(input("Enter second number:"))
    print("Answer =",a - b)

elif choice == 3:   
    a= float(input("Enter first number:"))
    b= float(input("Enter second number:"))
    print("Answer =",a * b)

elif choice == 4:
    a= float(input("Enter first number:")) 
    b= float(input("Enter second number:"))   
    print("Answer =",a / b)

elif choice == 5:
    a= float(input("Enter base number:"))
    b= float(input("Enter power:"))
    print("Answer =",a ** b)

elif choice == 6:
    a= float(input("Enter number:"))    
    print("Square Root =", math.sqrt(a))

elif choice == 7:
    obtained= float(input("Enter obtained value:"))
    total= float(input("Enter total value:"))
    print("Percentage =",(obtained/total) * 100,"%")    


else:
    print("Invalid Choice!")