#creating a user and password
userName = input("enter an user name to create : ")
password = input("enter a password to create : ")

if len(userName)< 5 :
    print("the user name is too short") 
elif len(password)< 8 :
    print("the password is too short \nplease re enter the password")
else:
    print("username and pass word created successfully")
    print(f"your username is {userName} ")
    print(f"your password is {password} ")