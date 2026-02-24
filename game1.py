'''
Snake Water Gun Game
1 is a snake
-1 is a water
0 is a gun
'''
import random
computer=random.choice([-1,0,1])
youstr=input("Enter a choice (s,w,g):")
youdict={"s":1,"w":-1,"g":0}
reversedict={1:"snake",-1:"water",0:"gun"}
you=youdict[youstr]
print(f"Your choice is {reversedict[you]}\nComputer choice is {reversedict[computer]}")
if computer==you:
    print("It's a draw")
else:
    if (computer==1 and you==-1):
        print("You Lose!")
    elif(computer==1 and you==0):
        print("You Win!")
    elif(computer==-1 and you==1):
        print("You Win!")
    elif(computer==-1 and you==0):
        print("You Lose!")
    elif(computer==0 and you==1):
        print("You Lose!")
    elif(computer==0 and you==-1):
        print("You Win!")
    else:
        print("Somthing is wrong")