#guess game
import random 
import time
computer=random.randint(1,100)
print("-----------lets play a game-----------\n")
print("press y to continue n to exit") 
u=input()
guesses=0
if not u == "n":
  print("-----Rules-----\n")
  print("you have three chances\n" 
  "you have to guess the correct no.")
else:
  print("bye")
  exit()
print("press s to continue")
us=input()
while us == "s":
    print("__start the game__\n gusee the no:")
    user=int(input())
    if user < computer:
       print("you have gussed less than the number")
       guesses+=1
    elif user > computer:
       print("you have gussed greater than the number")
       guesses+=1
    else:
       print("you won ")
       print(f"you have guessed the number {user} correctly")
       print(f"your guesses {guesses}")
