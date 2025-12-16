"""
1 for rock
-1 for paper
0 for scissor
"""
import random

computer = random.choice([-1, 0, 1])
user_choice = input("Enter your choice: ")
youDist = {"r": 1, "p": -1, "s": 0}
reverseDict = {1: "rock", -1: "paper", 0: "scissor"}

you = youDist[user_choice]

print(f"you choice {reverseDict[you]}\ncomputer chose {reverseDict[computer]}")

if computer == you:
    print("its a draw")

elif computer ==-1 and you ==1 :
    print("you win!")

elif computer ==-1 and you ==0 :
    print("you lose!")

elif computer ==1 and you ==-1 :
    print("you lose!")

elif computer ==1 and you ==0 :
    print("you win!")

elif computer ==0 and you ==-1 :
    print("you win!")

elif computer ==0 and you ==1 :
    print("you lose!")

else:
    print("something went wrong")