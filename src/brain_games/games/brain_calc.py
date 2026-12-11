import random

RULE = "What is the result of the expression?"


def generate_round():
    num1 = random.randint(1, 10)
    num2 = random.randint(1, 10)
    op = random.choice(["+", "-", "*"])
    question = f"{num1} {op} {num2}"
    # Используем eval безопасно, так как контролируем входные данные
    correct_answer = str(eval(question)) 
    return question, correct_answer