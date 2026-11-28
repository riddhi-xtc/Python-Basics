print("================================")
print("       PYTHON QUIZ GAME")
print("================================")

questions = [
    "1. Which language are we learning?",
    "2. Which function displays output?",
    "3. Which keyword is used for a loop?",
    "4. Which data type stores True or False?",
    "5. Which function takes user input?"
]

options = [
    ["A. Java", "B. Python", "C. C++"],
    ["A. print()", "B. input()", "C. len()"],
    ["A. if", "B. break", "C. for"],
    ["A. String", "B. Integer", "C. Boolean"],
    ["A. input()", "B. print()", "C. range()"]
]

answers = ["B", "A", "C", "C", "A"]

score = 0

for i in range(len(questions)):
    print("\n" + questions[i])

    for option in options[i]:
        print(option)

    answer = input("Enter your answer: ").upper()

    if answer == answers[i]:
        print("Correct answer!")
        score = score + 1

    else:
        print("Incorrect answer!")

print("\n================================")
print("          QUIZ RESULT")
print("================================")

print("Your score:", score, "/", len(questions))

if score == 5:
    print("Excellent performance!")

elif score >= 3:
    print("Good job! Keep learning.")

else:
    print("Keep practising!")

print("================================")