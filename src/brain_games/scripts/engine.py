def run_game(name, rule, generate_round):
    print(rule)
    
    for _ in range(3):
        question, correct_answer = generate_round()
        print(f"Question: {question}")
        
        user_answer = input("Your answer: ")
        
        if user_answer == correct_answer:
            print("Correct!")
        else:
            print(f"'{user_answer}' is the wrong answer ;(. The correct answer was '{correct_answer}'.")
            print(f"Let's try again, {name}!")
            return
            
    print(f"Congratulations, {name}!")