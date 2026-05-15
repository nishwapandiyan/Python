questions =("1.what is 2+2?",
            "2.what is 3*2?",
            "3.what is 4-1?",
            "4.what is 4/2?")

options = (("A.4", "B.5","C.6","D.7"),
           ("A.7","B.6","C.9","D.3"),
           ("A.2","b.4","C.6","D.3"),
           ("A.5","B.6","C.2","D.7"))

answers = ("A","B","D","C")

guesses=[]
score = 0
question_num = 0

for question in questions:
    print("-----------------------------")
    print(question)
    for option in options[question_num]:
        print(option)
    guess = input("Enter your guess:").upper()
    guesses.append(guess)
    if guess == answers[question_num]:
        score+=1
        print("CORRECT!!")
    else:
        print("INCORRECT!!")
        print(f"{answers[question_num]} is the answer")
    question_num+=1

print("------------------")
print("---- RESULTS ----")
print("------------------")

print("answers:",end=" ")
for i in answers:
    print(i,end=" ")
print()

print("guesses:",end=" ")
for j in guesses:
    print(j,end=" ")
print()

score = int(score/len(questions)*100)
print(f"Your score is:{score}%")