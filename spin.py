import random
import time
def spin():
 while True:
  print("press y to spin or n to exit")
  user=input("").lower()
  if  user=='y':
   print("spinning.....")
   for i in range(3,0,-1):
    time.sleep(1)
    print(i)
  if user=='n':
   print("bye")
   exit()
  else:
   if user!='y'and user!='n':
    print("invalid input,try again")
    continue
   
  symbol=['🍒', '🍋', '🍊', '🍉', '🍇']
  result=[]
  for i in range(3):
   result.append(random.choice(symbol))
  print("---------")
  for j in result:
   print(j,end='|')
  print("\n---------")
  if result[0]==result[1]==result[2]:
    print("\"JACKPOT\" YOU WON!!!!!")
    exit()
  else:
    print("you lost,Try again")

  
print("Welcome to the spin Machine Game!")
spin()
   
   

