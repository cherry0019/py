
from words import wordsanime
import random
life={0:"❤️  ❤️  ❤️ ",
      1:"❤️  ❤️",
      2:"❤️",
      3:" "} 


def hidden_answer(hide):
   print(" ".join(hide))

def hearts(guesscount):
   for i in life[guesscount]:
      print(i,end="")
      
def display_answer(answer):
   print(" ".join(answer))

    
def main():
 answer=random.choice(wordsanime).lower()
 hide=["_"]*len(answer)
 guesscount=0
 guessedletters=set()
 r=True
 print("lets start the game")
 while r:
  print("----------------------")
  print("your lifes:\n")
  hearts(guesscount)
  print("\n----------------------")
  hidden_answer(hide)
  guess=input("enter your guess:").lower()
  if guess.isdigit():
       print("please enter a letter")
       continue
  if len(guess)>1:
       print("please enter only one letter")
       continue
  if guess in answer:
     for i in range(len(answer)):
        if answer[i]==guess:
           hide[i]=guess
           guessedletters.add(guess)
  if guess not in answer:
     print("\"wrong guess\",Try again")
     guesscount+=1
  if guess in guessedletters:
     print("you already guessed that letter,try another one")

  if guesscount==3:
     print("\n----------------------")
     print("you lost to find the anime ")
     print("the correct anime is :")
     display_answer(answer)
     print("\n----------------------")
     r=False
    


if __name__=="__main__":
    main()
 