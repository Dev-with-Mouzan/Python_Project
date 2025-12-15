def quiz_game():
    questions = {
        "What is the capital of France?": "Paris",
        "What does CPU stand for?": "Central Processing Unit",
        "Which planet is known as the Red Planet?": "Mars",
        "What is 5 + 7?": "12",
        "Who wrote 'Hamlet'?": "Shakespeare"
    }
    
    score = 0
    print("Welcome to the Quiz Game!\n")
    
    for question, answer in questions.items():
        print(question)
        user_answer = input("Your answer: ")
        
        if user_answer.lower() == answer.lower():
            print("Correct!")
            score += 1
        else:
            print(f"Wrong! The correct answer is {answer}.")
        print()
        
    print(f"Game Over! Your score: {score}/{len(questions)}")

if __name__ == "__main__":
    quiz_game()
