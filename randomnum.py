import random

number = random.randint(1, 100)
print("Guess the number between 1 and 100!")


previous_guess = None

while True:
    try:
        guess_input = input("Your guess: ")
        guess = int(guess_input)
    except ValueError:
        print("Please enter a valid integer.")
        continue

    if guess == number:
        print("You got it!")
        break

    if previous_guess is None:
        print("Try again")
    else:
        old_diff = abs(number - previous_guess)
        new_diff = abs(number - guess)

        if new_diff < old_diff:
            print("Warmer!")
        elif new_diff > old_diff:
            print("Colder!")
        else:
            print("Same distance as before.")

 
    previous_guess = guess
