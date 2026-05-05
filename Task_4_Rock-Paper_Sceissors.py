import random

choices = ["Rock","Paper", "Scissors"]

A = input("Enter Rock/Paper/Scissors :")
B = random.choice(choices)

print("Device :",B)

if A == B:
    print("Draw")
elif(A == "Rock" and B == "Scissors") or \
    (A == "Paper" and B == "Rock") or \
    (A == "Scissors " and B == "Paper"):
        print("You Win")
else:
    print("You Lose")
    
