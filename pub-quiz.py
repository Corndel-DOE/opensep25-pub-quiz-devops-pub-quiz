# Welcome message for the quiz
print("Welcome to the Pub Quiz!")

# List of questions, options, and answers
quiz_questions = [
    {
        "question": "Which planet is known as the Red Planet?",
        "options": ["A) Venus", "B) Mars", "C) Jupiter", "D) Saturn"],
        "answer": "B"
    },
    {
        "question": "Who wrote the play 'Romeo and Juliet'?",
        "options": ["A) Charles Dickens", "B) Mark Twain", "C) Jane Austen", "D) William Shakespeare"],
        "answer": "D"
    },

    {
        "question": "What is the main ingredient in traditional Guinness beer?",
        "options": ["A) Barley", "B) Wheat", "C) Corn", "D) Rye"],
        "answer": "A"
    },
    {
        "question": "Name the UK city famous for its Roman baths:",
        "options": [],  # Non-multiple-choice question
        "answer": "BATH"
    }

    # Learners can add more questions here following the same structure
]

#Initialise score
score = 0

# Loop through each question
for question in quiz_questions:
    # Display the question and options
    print(question["question"])
    for option in question["options"]:
        print(option)
    
    # Get the user's answer
    user_answer = input("Your answer (A, B, C, D): ").strip().upper() # Ensuring the input is uppercase for comparison
    
    # Check if the answer is correct
    if user_answer == question["answer"]:
        print("Correct!")
        score += 1
    else:
        print(f"Wrong! The correct answer was {question['answer']}.")


# Display final score
print(f"Your final score is {score} out of {len(quiz_questions)}.")


# Performance summary

# Performance summary
total = len(quiz_questions)
print(f"\nYou scored {score}/{total}.")
if score == total:
    print("Performance: Top marks! You’re the landlord of knowledge—time for a celebratory pint!")
elif score >= total * 0.75:
    print("Performance: Great job! You’ve earned a round on the house.")
elif score >= total * 0.5:
    print("Performance: Not bad—grab yourself a half pint and keep quizzing!")
else:
    print("Performance: Ouch! Better stick to the crisps and try again next time.")

# Goodbye message
print("Thanks for playing the Pub Quiz!")
