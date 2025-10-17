from src.utils.input_validator import get_valid_input
from src.game_logic.hint_generator import provide_hint
from src.game_logic.scorer import decrease_score
from src.game_logic.number_generator import generate_random_number

def main():
    score = 100
    actual_number = generate_random_number(1, 100)

    while True:
        user_input = get_valid_input(1, 100)
        if user_input == actual_number:
            print(f"Your guess is Correct! your score: {score}")
            break
        else:
            provide_hint(user_input, actual_number)
            score = decrease_score(score, 10)

if __name__ == '__main__':
    main()