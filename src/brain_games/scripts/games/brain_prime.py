import random

from brain_games.scripts.engine import run_game
from brain_games.cli import welcome_user

RULE = 'Answer "yes" if given number is prime. Otherwise answer "no".'


def is_prime(number):
    """Проверяет, является ли число простым."""
    if number < 2:
        return False
    for i in range(2, int(number ** 0.5) + 1):
        if number % i == 0:
            return False
    return True


def generate_round():
    """Генерирует случайное число и возвращает (вопрос, ответ)."""
    number = random.randint(1, 100)
    question = str(number)
    correct_answer = "yes" if is_prime(number) else "no"
    return question, correct_answer


def play(name):
    run_game(name, RULE, generate_round)


def main():
    name = welcome_user()
    play(name)


if __name__ == "__main__":
    main()