#cart
items=[]
prices=[]
n=0
while n<=2:
    item=(input("enter your items(press quit to the quit program ) : "))
    if item == "quit":
        break
    else:
        prices.append(float(input("enter the price of item : ")))
        items.append(item)
print("       your cart items     ")
print("items :")
for x in items:
 print(x,end= ",")
print()
print("prices :")
for y in prices:
 print(y,end=",")
print()

print(f"your total cart price is :{sum(prices)}") 
