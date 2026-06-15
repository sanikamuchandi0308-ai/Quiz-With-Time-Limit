import time

# Quiz Questions
questions = [
    {
        "question": "What is the capital of India?",
        "options": ["A. Mumbai", "B. Delhi", "C. Chennai", "D. Kolkata"],
        "answer": "B"
    },
    {
        "question": "Which keyword is used to define a function in Python?",
        "options": ["A. function", "B. define", "C. def", "D. func"],
        "answer": "C"
    },
    {
        "question": "Which data structure stores key-value pairs?",
        "options": ["A. List", "B. Tuple", "C. Set", "D. Dictionary"],
        "answer": "D"
    },
    {
        "question": "What is 10 + 20?",
        "options": ["A. 20", "B. 30", "C. 40", "D. 50"],
        "answer": "B"
    },
    {
        "question": "Which file mode is used to read a file?",
        "options": ["A. w", "B. a", "C. r", "D. x"],
        "answer": "C"
    }
]

# User Details
name = input("Enter Your Name: ")

score = 0
time_limit = 60  # seconds
start_time = time.time()

print("\n===== QUIZ STARTED =====")
print("You have 60 seconds to complete the quiz.\n")

for i, q in enumerate(questions, start=1):

    elapsed_time = time.time() - start_time

    if elapsed_time > time_limit:
        print("\nTime's Up!")
        break

    print(f"\nQ{i}. {q['question']}")

    for option in q["options"]:
        print(option)

    answer = input("Enter your answer (A/B/C/D): ").upper()

    if answer == q["answer"]:
        score += 1

# Result
percentage = (score / len(questions)) * 100

print("\n===== QUIZ RESULT =====")
print("Name:", name)
print("Score:", score, "/", len(questions))
print("Percentage:", percentage, "%")

if percentage >= 50:
    print("Status: PASS")
else:
    print("Status: FAIL")

# Save Result to File
with open("quiz_results.txt", "a") as file:
    file.write(f"Name: {name}\n")
    file.write(f"Score: {score}/{len(questions)}\n")
    file.write(f"Percentage: {percentage}%\n")
    file.write("----------------------\n")

print("\nResult saved successfully in quiz_results.txt")