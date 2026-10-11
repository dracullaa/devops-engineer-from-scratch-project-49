def run_game(name, rule, generate_round):
    print(rule)
    
    for _ in range(3):
        question, correct_answer = generate_round()
        print(f"Question: {question}")
        
        user_answer = input("Your answer: ")
        
        if user_answer == correct_answer:
            print("Correct!")
        else:
            print(f"'{user_answer}' is wrong answer ;(. Correct answer was '{correct_answer}'.")
            return
            
    print(f"Congratulations, {name}!")