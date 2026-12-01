secret_number = 7

print("Welcome to Number Guessing Game!")

guess = int(input("Guess a number from 1 to 10: "))

if guess == secret_number:
    print("Congratulations! You guessed it!")
elif guess < secret_number:
    print("Your number is too small!")
else:
    print("Your number is too big!")
