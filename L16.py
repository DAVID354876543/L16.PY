import random
playing = True
number = str(random.randint(0, 9))

print("WELCOME TO MY SPECIAL GUESSING GAME!")
print("I have chosen a number between 0 and 9. Can you guess what it is? \n")

while playing:
    guess = input("Enter your guess:")
    if number == guess:
        print("You guessed the number, it was,", number)
        playing = False
    else:
        print("Wrong number, try again \n")