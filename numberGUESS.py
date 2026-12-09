import random
number = random.randint(1,100)
secret = number

for i in range(1, 6):
    ask = int(input("Enter a Guess between 1 to 100: "))
    if ask > secret:
        print("Number is greater than Secret")
    elif ask < secret:
        print("Number is smaller than Secret")
    elif ask == secret:
        print("Your Guess was correct!")
        break
    print("Number of tries left:", 5-i)
else:
        print("Anyways the Secret was:", secret)
    

