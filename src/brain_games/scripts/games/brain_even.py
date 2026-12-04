import random

from brain_games.scripts.engine import run_game
from brain_games.cli import welcome_user

RULE = 'Answer "yes" if the number is even, otherwise answer "no".'


def generate_round():
    number = random.randint(1, 100)
    question = str(number)
    correct_answer = "yes" if number % 2 == 0 else "no"
    return question, correct_answer


def play(name):
    run_game(name, RULE, generate_round)


def main():
    name = welcome_user()
    play(name)


if __name__ == "__main__":
    main()