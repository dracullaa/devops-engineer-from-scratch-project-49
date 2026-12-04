import random

from brain_games.scripts.engine import run_game
from brain_games.cli import welcome_user

RULE = "What is the result of the expression?"


def generate_round():
    num1 = random.randint(1, 10)
    num2 = random.randint(1, 10)
    op = random.choice(["+", "-", "*"])
    question = f"{num1} {op} {num2}"
    correct_answer = str(eval(question))
    return question, correct_answer


def play(name):
    run_game(name, RULE, generate_round)


def main():
    name = welcome_user()
    play(name)


if __name__ == "__main__":
    main()