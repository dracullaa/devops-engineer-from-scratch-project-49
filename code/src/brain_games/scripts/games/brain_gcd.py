import random
import math

from brain_games.scripts.engine import run_game
from brain_games.cli import welcome_user

RULE = "Find the greatest common divisor of given numbers."

def divider():
    num1 = random.randint(1, 10)
    num2 = random.randint(1, 10)
    question = f"{num1} {num2}"
    correct_answer = str(math.gcd(num1, num2))
    
    return question, correct_answer
    
    
def play(name):
    run_game(name, RULE, divider)


def main():
    name = welcome_user()
    play(name)


if __name__ == "__main__":
    main()