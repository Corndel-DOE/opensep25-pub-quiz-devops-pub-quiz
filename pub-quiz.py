# Welcome message for the quiz
print("Welcome to the Pub Quiz!")

# List of questions, options, and answers
quiz_questions = [
    {
        "question": "What is the capital of France?",
        "options": ["A) London", "B) Paris", "C) Berlin", "D) Madrid"],
        "answer": "B"
    },
    {
        "question": "What is 2 + 2?",
        "options": ["A) 3", "B) 4", "C) 5", "D) 22"],
        "answer": "B"
    },
        {
        "question": "Which fruit is used to make wine?",
        "options": ["A) Apple", "B) Grape", "C) Banana", "D) Orange"],
        "answer": "B"
    },
        {
        "question": "What colour is the sky on a clear day?",
        "options": ["A) Green", "B) Blue", "C) Red", "D) Yellow"],
        "answer": "B"
    },
        {
        "question": "What does “www” stand for in a website address?",
        "options": ["A) Wide World Web", "B) World Wide Web", "C) Web World Wide", "D) World Web Wide"],
        "answer": "B"
    },
    # Learners can add more questions here following the same structure
]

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
    else:
        print(f"Wrong! The correct answer was {question['answer']}.")

# Goodbye message
print("Thanks for playing the Pub Quiz!")
