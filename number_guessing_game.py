import random

def number_guessing_game():
    attempts = 0
    number = random.randint(1, 100)

    try:
        answer = input("I'm thinking of a number from 1 to 100. What is the number?\n")
        answer = int(answer)

        while answer != number:
            if answer > number:
                print("That number is too high. You've got this!!!")
                attempts += 1
                answer = input("Try again: ")
                answer = int(answer)

            if answer < number:
                print("That number is too low. You've got this!!!")
                attempts += 1
                answer = input("Try again: ")
                answer = int(answer)
        

        print(f"Thats the correct answer!!! It took you {attempts} attempts. Good Job!!!")
        print()
        response = input("Would you like to play again? (Y/n)")
        if response == "" or response.lower() == "y" or response == " ":
            return number_guessing_game()
        else:
            return
    except ValueError:
        print("Please enter a valid number.")
        return number_guessing_game()
    
number_guessing_game()