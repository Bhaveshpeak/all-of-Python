def add(a, b):
    return a + b
def sub(a, b):
    return a - b
def multiply(a, b):
    return a * b
def divide(a, b):
    return a / b
result = 0
ask = int(input("Enter first no: "))
ask2 = int(input("Enter second no: "))

ask3 = input("enter a sign: ")

if (ask3 == "+"):
    result = add(ask, ask2)
elif (ask3 == "-"):
    result = sub(ask, ask2)
elif (ask3 == "*"):
    result = multiply(ask, ask2)
elif ask2 == 0 and ask3 == "/":
    print("not possible")
elif (ask3 == "/"):
    result = divide(ask, ask2)
else:
    print("not a correct Arithmetic operator!")


print("Calculation:",result)

