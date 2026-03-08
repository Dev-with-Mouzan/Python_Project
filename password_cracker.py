# password cracking through python 
import random
import os
password=input("Enter your password: ")

pwd=["a","b","c","d","e","f","g","h","i","j","h","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z",0,1,2,3,4,5,6,7,8,9]

guess=""
while(guess!=password):
    guess=""
    for letter in range(len(password)):
        guess_letter=pwd[random.randint(0,17)]
        guess+=str(guess_letter)
        print(guess)
        print("Cracking password...")
        os.system("clear")

print("Password cracked! The password is: "+guess)