import random

number = random.randint(1, 100)

print("🎯 Guess a number between 1 and 100")

attempts = 0

while True:
    guess = int(input("Enter your guess: "))
    attempts += 1

    if guess > number:
        print("Too High!")
    elif guess < number:
        print("Too Low!")
    else:
        print(f"Correct! Attempts: {attempts}")
        break