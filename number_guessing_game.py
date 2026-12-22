import random

def system():
    won = False
    number_of_turns = 0
    secret_number = random.randint(1, 100)

    name = input("What is your name? ")

    print("Welcome, ", name)
    print("I have chosen a number between 1 and 100.")

    while number_of_turns < 7:
        print("You still have attempts!")    
        while True:
            try:
                guess = int(input("Guess a number: "))
                break
            except ValueError:
                print("Please enter a valid number between 1 and 100!")
        if guess == secret_number:
            number_of_turns += 1
            won = True
            break
        elif guess > 100:
            print("Invalid input! Please enter a number between 1 and 100")
        elif guess < 1:
            print("Invalid input! Please enter a number between 1 and 100")
        elif guess < secret_number:
            print("Too low, try again")
            number_of_turns += 1
            print("You have ", 7 - number_of_turns, " turns remaining ")
        else:
            print("Too high, try again")
            number_of_turns += 1
            print("You have ", 7 - number_of_turns, " turns remaining ")
    if won:
        print("You won!")
        print("You won in ",number_of_turns, " turns")
    elif number_of_turns == 7:
        print("Game Over!!! Too many attempts")

playing = "y"

while playing == "y":
    system()
    playing = input("Do you want to play again? (Y/N) ").lower()

print("Goodbye!!!")