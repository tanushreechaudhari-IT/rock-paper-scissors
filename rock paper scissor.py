import random

for i in range(5):

 computer = random.choice(["Rock","Paper","Scissors:"])
 user  = input("Enter Rock, Paper, Scissors:")
 print("Computer Choice",computer)

if computer==user:
    print("Its Draw!")

elif computer=="Rock" and user=="Scissors":
    print("Computer win!")
elif computer=="Paper" and user=="Rock":
    print("Computer win!")
elif computer=="Scissors" and user=="Paper":
    print("Computer win!")
else:
    print("You win!")