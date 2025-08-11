import random
num = int(input("Please enter a number to be guessed 1-25: "))
min = 1
max = 25
guess = random.randint(min, max)
counter = 1
print(f"Guess number {counter}: {guess}")

while num != guess:
    counter += 1
    if num < guess:
        max = guess - 1
    elif num > guess:
        min = guess + 1

    guess = random.randint(min, max)
    print(f"New range to guess from {min} to {max}")
    print(f"Guess number {counter}: {guess}")


print(f"Completed in {counter} guesses")