import random

MIN_LENGTH = 5
MAX_LENGTH = 10
RULE = 'What number is missing in the progression?'


def generate_round():
    start = random.randint(1, 50)
    step = random.choice([n for n in range(-10, 11) if n != 0])
    length = random.randint(MIN_LENGTH, MAX_LENGTH)

    progression = [start + index * step for index in range(length)]
    hidden_index = random.randint(0, length - 1)
    
    correct_answer = str(progression[hidden_index])
    progression[hidden_index] = '..'
    
    question = ' '.join(str(n) for n in progression)
    return question, correct_answer