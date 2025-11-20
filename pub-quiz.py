# Welcome message for the quiz
print ("welcome to the underground pub quiz")
print ("Brough to you by our sponcers the random fish & chips shop")

# List of questions, options, and answers
quiz_questions = [
    {
        "question": "What is the capital of France?",
        "options": ["A) London", "B) Paris", "C) Berlin", "D) Madrid"],
        "answer": "B"
    },
    {
        "question": "What is the meaning of life?",
        "options": ["A) 42", "B) An egg", "C) A giant turtel floating through space", "D) who knows"],
        "answer": "A"
    },

    {
        "question": "World Famous Auther jrr tolkien made an amazing fanatsy seriers but what was his",
        "options": ["A) The Hobbit", "B) Lord Of The Rings", "C) HitchHikers Guide To the galexy", "D) who knows"],
        "answer": "A"
    },
    {
        "question": "If life give you lemons what do you make out of it",
        "options": ["A) Lemonaded", "B) Cake", "C) Soup", "D) A Ford f-150 pickup truck"],
        "answer": "A"
    },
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
