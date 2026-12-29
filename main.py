import random

def number_guessing_game():
    print("\n================================")
    print("      NUMBER GUESSING GAME")
    print("================================")
    print("I have selected a number between 1 and 100.")
    print("Can you guess the correct number?")
    
    secret_number = random.randint(1, 100)
    attempts = 0
    max_attempts = 7

    while attempts < max_attempts:
        try:
            guess = int(input("\nEnter your guess: "))

            if guess < 1 or guess > 100:
                print("Please enter a number between 1 and 100.")
                continue

            attempts += 1

            if guess < secret_number:
                print("Too low! Try a higher number.")

            elif guess > secret_number:
                print("Too high! Try a lower number.")

            else:
                print("\nCongratulations! You guessed the correct number!")
                print(f"The correct number was {secret_number}.")
                print(f"You guessed it in {attempts} attempts.")
                return

            print(f"Attempts remaining: {max_attempts - attempts}")

        except ValueError:
            print("Invalid input! Please enter a valid number.")

    print("\nGame Over!")
    print(f"The correct number was {secret_number}.")
    print("Better luck next time!")


def main():
    print("Welcome to the Number Guessing Game!")

    while True:
        number_guessing_game()

        play_again = input("\nDo you want to play again? (yes/no): ").lower()

        if play_again not in ["yes", "y"]:
            print("\nThank you for playing!")
            print("See you again!")
            break


if __name__ == "__main__":
    main()