#quiz
questions=("1)which character wears straw hat ?",
           "2)which character has a blindfold ?",
           "3)which character has a yellow hair ?")
options=(("a.LUFFY","b.SUKUNA","c.TANJIRO","d.HINATA"),
         ("a.KAKASHI","b.GOJO","c.ZORO","d.SASUKE"),
         ("a.GOJO","b.KAKASHI","c.NARUTO","d.DOREMON"))
a=("a","b","c")
guess=[]
score=0
q_no=0
name=input("enter your name:")
print(f"-------WELCOME TO ANIME QUIZ {name}-------\n\n\n------ THERE WIL BE THEREE QUESTIONS------\n\n\n\t------ANSWER CORRECTLY {name}------\n" )
print("do you want to continue ? (yes/no)")
v=input().lower()
if v =="yes":
    print("lets start the quiz")
else:
   print("bye bye")
   exit()
print("Here are the questions :\n\n")
for x in questions:
    print("------------------------")
    print(x )
    print()
    for y in options[q_no]:
        print(y)
    g=input("enter your answer:").lower()
    guess.append(g)
    if g == a[q_no]:
     print("correct")
     score+=1
    else:
     print("wrong")
     print(f"correct answer is {a[q_no]}")
    q_no+=1
    print()

print("quiz is over\n\n")
print("LETS SEE YOUR SCORE")
score=int(score/q_no*100)
print(f"your score is {score}%")
if score == 100:
    print("you are true anime fan")
else:
    print("you need to watch more anime\n")

print(f"--------\"THANK U FOR PLAYING {name} \"---------\n\n")
print("--------\"SAYONARA\"---------\n\n")

   


