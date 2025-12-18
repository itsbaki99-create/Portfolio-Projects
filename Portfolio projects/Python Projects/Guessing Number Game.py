import random

number = random.randint(1,10)

while True:
    guess = int(input("Guess the number 1 to 10: "))

    if guess < number:
        print("Its low - guess high")

    elif guess > number:
        print("Its high - guess low")

    else :
        print("You Win")
        break
 
