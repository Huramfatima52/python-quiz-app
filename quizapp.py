print("====================================")
print("******WELCOME TO THE QUIZ APP******")
print("====================================")
print("Type your answers carefully, Let's begin!\n")

Questions = [
    ("What is the Capital of Pakistan?" , "Islamabad"),
    ("What is the largest animal on Earth?" , "Blue Whale"),
    ("What is 5+8?" , "13"),
    ("Which programming language are you learning now?" , "Python"),
    ("Which device is used to type on a computer?" , "Keyboard"),
    ("What color do you get when you mix red and yellow?" , "Orange")
]

score=0
for q , ans in Questions:
    user_ans=input(q + " ")
    if(user_ans==ans):
        print("Correct!")
        score+=1
    else:
        print("Wrong! The correct answer is:" , ans)    
total_q=len(Questions)
total_score=score
print("You got", total_score, "out of", total_q, ":)\n")        

print("=====================================")
print("******QUIZ COMPLETED******")
print("=====================================")
print("Thanks for playing the quiz! Come back again")
