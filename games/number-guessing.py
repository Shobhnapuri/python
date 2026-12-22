import random

number = random.randint(1, 1000)

while True:
    guess = int(input("Guess the number: "))

    if guess == number:
        print("Congratulations! You Win!")
        break

    elif guess > number:
        print("Too High! Try Again")

    else:
        print("Too Low! Try Again")
