def deposit(a):
    print(f"you have deposited this amount ₹{a}")
    return 0
def withdrawl(a):
    print(f"you have withdrawl this amount ₹{a}")
    return 0
def wallet_balance(balance):
    print(f"🕸️ your balance ₹{balance:.2f} 🕸️")
def main():
    balance=0.00
    print("————————————————————————————————")
    print("welcome to your bank account")
    print("————————————————————————————————")
    while True:
        
        print("Select any option in below for 1-4")
        print("————————————————————————————————")
        print("1.deposit")
        print("2.withdrawl")
        print("3.balance check")
        print("4.exit")
        
        choice=int(input("enter your choice:"))
        print("————————————————————————————————")
        if choice==1:
          print("————————————————————————————————")
          a= float(input("enter your amount ₹:"))
          print("————————————————————————————————")
          if a<0:
             print("invalid")
             print("————————————————————————————————")
          else:
             deposit(a)
             balance+=a
             print(f"NOW your balance \"₹{balance:.2f}\"")
             print("————————————————————————————————")
        elif choice==2:
         a= float(input("enter your amount ₹:"))
         print("————————————————————————————————")
         if a<0 or a>balance:
             print("insuffecient balance")
             print(f"you have only ₹{balance}")
             print("————————————————————————————————")
         else:
            withdrawl(a)
            balance-=a
            print(f"NOW your balance \"₹{balance:.2f}\"")
            print("————————————————————————————————")

         
        elif choice==3:
         print("————————————————————————————————")
         wallet_balance(balance)
         print("————————————————————————————————")
        elif choice==4:
           print("THANK U AND HAVE A NICE DAY👋")
           exit()

        else:
           print("invalid choice")
           return 0
           
           


if __name__=="__main__":
    main()