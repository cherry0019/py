#menu
menu_card={"biryani":200,
           "chicken curry":160,
           "veg curry":100,
           "drink":60,
           "ice cream":40}
cart=[]
total=0
print("Welcome to the restaurant")
print("\n\n")
print("menucard  :")
print("---------")
for i,j in menu_card.items():
    print(f"{i:10}:{j:10}")
    print("-----------------------")
print()
while True:
    food=input("waht do like to order(you can quit your order by exit):").lower()
    if food == "exit":
        break
        
    elif  food in menu_card:
        cart.append(food)
print("your cart items are:")
for i in cart:
    print(i)

for food in cart:
    total+=menu_card[food]
s = len(cart)
print(f"your total bill for {s} items is {total}")

    
    