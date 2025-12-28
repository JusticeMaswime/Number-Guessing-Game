import random
import os


# Clears the console
def clear_console():
    os.system('cls' if os.name == 'nt' else 'clear')

# Compares the player's guess to the random number
def evaluate_guess(guess_num):
    if (guess_num == random_num):
        return {'result': True, 'details': "Correct Guess"}
    elif (guess_num < random_num):
        return {'result': False, 'details': "Too Low"}
    else:
        return {'result': False, 'details': "Too High"}


# Game logic
will_play = True
random_num = 0
while (will_play):
    clear_console()
    random_num = random.randint(1, 100)
    print("=====Number Guessing Game=====\n")
    print("RULES: You need to guess a number between 1 and 100 (inclusive). \n" \
        "You will be told whether your guess was correct, too low or too high. To keep \n" \
        "the game interesting, you will only have 5 attempts. GOOD LUCK :)")

    num_of_attempts = 1
    while (num_of_attempts <= 5):
        guess_num = int(input("Enter a number between 1 and 100: "))
        result = evaluate_guess(guess_num)
        if (result['result'] == True):
            print(f"CONGRATULAIONS, XD. You were able to get the correct guess in {num_of_attempts} attempts.")
            break
        print(result['details'])
        num_of_attempts += 1

    if (num_of_attempts > 5):
        print(f"Oops, you couldn't guess the number in 5 attempts. The correct number was {random_num}")
    
    will_play = True if (input("Do you still want to play (Y/N)? ").lower() == "y") else False

