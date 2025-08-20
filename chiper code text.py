import string
import random

chars=" "+string.punctuation+string.ascii_letters+string.digits
chars=list(chars)
keys=chars.copy()
random.shuffle(keys)
#print(f'chars:{chars}')
#print("----------------------------------------------------------------------------------------------------------------------------------------")
#print(f'keys:{keys}')

userText=input("enter the text to encrypt :")
code= " "
for i in userText:
    index=chars.index(i)
    code+=keys[index]
print("the txt after encryption is:",code)

user2=input("so you wnat to decrypt the above text?(y/n) ").lower()

if user2=="y":
    userText2=input("enter the text to decrypt :")
    code2=""
    for j in userText2:
        index2=keys.index(j)
        code2+=chars[index2]
    print("the txt after decryption is:",code2)
else:
    print("ok, bye!")
    exit()





