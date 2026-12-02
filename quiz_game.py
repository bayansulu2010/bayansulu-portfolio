questions = [
    {
        "question": "What is the capital of Kazakhstan?",
        "options": ["A. Almaty", "B. Astana", "C. Shymkent"],
        "answer": "B"
    },
    {
        "question": "Which language is used for Python programming?",
        "options": ["A. Python", "B. HTML", "C. CSS"],
        "answer": "A"
    },
    {
        "question": "What does CPU stand for?",
        "options": ["A. Central Processing Unit", "B. Computer Personal Unit", "C. Control Program Utility"],
        "answer": "A"
    },
    {
        "question": "What is 5 * 5?",
        "options": ["A. 10", "B. 20", "C. 25"],
        "answer": "C"
    },
    {
        "question": "Which one is a programming language?",
        "options": ["A. Python", "B. Google", "C. Windows"],
        "answer": "A"
    }
]

score = 0

print("===== PYTHON QUIZ GAME =====")

for q in questions:
    print("\n" + q["question"])

    for option in q["options"]:
        print(option)

    answer = input("Your answer: ").upper()

    if answer == q["answer"]:
        print("Correct!")
        score += 1
    else:
        print("Wrong answer!")

print("\n===== FINAL RESULT =====")
print("Your score:", score, "/", len(questions))
