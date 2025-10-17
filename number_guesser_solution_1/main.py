import random

def validate_digit(user_guess):
    if not user_guess.isdigit():
        print("Invalid input. Please try again.")
        return False
    
    user_guess = int(user_guess)
    if user_guess > 100 or user_guess < 1:
        print("Your guess is out of range, your guess must be between 1 and 100.")
        return False
    
    return True

def main():
    rand_num = random.randint(1, 100)
    score = 100

    while True:
        user_guess = input("Guess a number between 1 to 100: ")

        if user_guess == 'q':
            print("Thank you for playing, goodbye!")
            break

        if not validate_digit(user_guess):
            continue

        user_guess = int(user_guess)
        if rand_num > user_guess:
            print("Your guess is low, try again.")
        elif rand_num < user_guess:
            print("Your guess is high, try again.")
        else:
            print("You guessed the correct number!")
            print(f"Your score is: {score}")
            wanna_play = input("Do you want to play again? (y/n)")
            if wanna_play == 'y':
                rand_num = random.randint(1, 100)
                print("Goodbye!")
            break

        score -= 10
        score = max(score, 0)

if __name__ == '__main__':
    main()