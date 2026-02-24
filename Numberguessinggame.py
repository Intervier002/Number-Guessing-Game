num = 1
import random

print("Welcome to the number guessing game!You have to guess a number between 1 and 100.You have 10 attempts")
secret_number = random.randint(1, 100)
attempts = 10
is_guessed = False
while num <= 10:
    print(f"You have {attempts} attempts left")
    user_guess = int(input("Guess a number between 1 and 100: "))
    if user_guess == secret_number:
        print("You guessed the number")
        is_guessed = True
        break
    else:
        if user_guess < secret_number:
            higher_lower = "higher"
        else:
            higher_lower = "lower"
        print(f"You guessed the wrong number!! Try {higher_lower}.")
    num += 1
    attempts -= 1

if is_guessed == False:
    print(f"Bad luck, you couldn't guess the number and exhausted all your attempts")

print(f"Game Over. The secret number was {secret_number}")