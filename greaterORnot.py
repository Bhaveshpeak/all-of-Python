numero1 = int(input("Enter first number: "))
numero2 = int(input("Enter second number: "))
if numero1 > numero2:
    print(numero1, "is greater than", numero2)
elif numero1 < numero2:
    print(numero2, "is greater than", numero1)
else:
    print("Both are equal")