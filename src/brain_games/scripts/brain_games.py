from brain_games.cli import welcome_user
from brain_games.engine import run_game
from brain_games.games import (
    brain_calc,
    brain_even,
    brain_gcd,
    brain_prime,
    brain_progression,
)


def main():
    welcome_user()


def even():
    run_game(brain_even)


def calc():
    run_game(brain_calc)


def gcd():
    run_game(brain_gcd)


def prime():
    run_game(brain_prime)


def progression():
    run_game(brain_progression)