import random

from brain_games.scripts.engine import run_game
from brain_games.cli import welcome_user

MIN_LENGTH = 5
MAX_LENGTH = 10
RULE = 'What number is missing in the progression?'


def generate_progression():
    """Генерирует арифметическую прогрессию и возвращает (вопрос, ответ)."""
    start = random.randint(1, 50)
    step = random.choice([n for n in range(-10, 11) if n != 0])
    length = random.randint(MIN_LENGTH, MAX_LENGTH)

    progression = [start + index * step for index in range(length)]

    hidden_index = random.randint(0, length - 1)
    correct_answer = str(progression[hidden_index])

    progression[hidden_index] = '..'
    question = ' '.join(str(n) for n in progression)

    return question, correct_answer


def play(name):
    run_game(name, RULE, generate_progression)


def main():
    name = welcome_user()
    play(name)


if __name__ == "__main__":
    main()