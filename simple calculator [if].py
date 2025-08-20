import math
operator=input("enter the operator( +,-,*,/,%,**,square root):")
print("to calculate any two numbers")
a=float(input("enter the number for a :"))
b=float(input("enter the number for b :"))
if operator == '+':
 print(f"the sum of {a} and {b} is {round(a+b,2)}")
elif operator == '-':
 print(f"the substraction of {a} and {b} is {(a-b,2)}")
elif operator == '*':
 print(f"the multiplication of {a} and {b} is {round(a*b,2)}")
elif operator == '/':
 print(f"the division of {a} and {b} is {round(a/b,2)}")
elif operator == '%':
 print(f"the modulo(will get remainder) of {a} and {b} is {round(a%b,2)}")
elif operator == '**':
 print(f" {a} power {b} is {round(pow(a,b),2)}")
elif operator == "square root":
  print(f"the square root of {a} and {b} is {(math.sqrt(a),math.sqrt(b))}")
else: 
 print("this operator is not installed")
 

