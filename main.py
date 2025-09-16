import random
print("Welcome to Guess the Number")
number = random.randint(1, 100)
while True:
    try:
        guess = int(input("Guess the number between 1 and 100: "))
        if guess == number:
            print("You guessed right!")
            break
        elif guess < number:
            print("Your guess is too low.")
            continue
        elif guess > number:
            print("Your guess is too high.")
            continue

    except ValueError:
        print("Please enter a number.")
    except Exception:
        print("Please enter a number.")

