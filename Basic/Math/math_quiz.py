import random

def run_quiz():
    """
    Runs the simple math quiz program.
    """
    score = 0
    
    print("🌟 Welcome to the Math Quiz! 🌟")

    # Get the number of questions from the user
    while True:
        try:
            num_questions = int(input("How many questions would you like to solve? "))
            if num_questions <= 0:
                print("Please enter a number greater than zero.")
                continue
            break
        except ValueError:
            print("Invalid input. Please enter a whole number.")

    print(f"\nGreat! You will be asked {num_questions} questions.")

    # Loop through the desired number of questions
    for i in range(1, num_questions + 1):
        num1 = random.randint(1, 10)  # Generate a random number between 1 and 10
        num2 = random.randint(1, 10)  # Generate another random number between 1 and 10
        correct_answer = num1 + num2
        
        print(f"\nQuestion {i}: What is {num1} + {num2}?")

        # Get user's answer and validate input
        while True:
            try:
                user_answer = int(input("Your answer: "))
                break
            except ValueError:
                print("Invalid input. Please enter a whole number.")

        # Check the answer and update the score
        if user_answer == correct_answer:
            print("✅ Correct!")
            score += 1
        else:
            print(f"❌ Incorrect. The correct answer was {correct_answer}.")

    # Display the final results
    print("\n--- Quiz Complete! ---")
    print(f"You got {score} out of {num_questions} questions correct.")
    if score == num_questions:
        print("🎉 You are a math genius! 🎉")
    elif score >= num_questions / 2:
        print("👍 Good job! Keep practicing.")
    else:
        print("📚 You might need a bit more practice.")

if __name__ == "__main__":
    run_quiz()
