#Snake,water and gun game by use python
#made by Samridhi 17-09-25 at 21:54

# 1=snake
# -1 =gun
# 0=water
import random
computer=random.choice(1,0,-1)
you=input("Enter your choice in small letter: ")
youChoose={"snake":1,"gun":-1,"water":0}
youChoice=youChoose[you]
ComputerChoose={1:"snake",0:"water",-1:"gun"}
print(f"You choose {you}")
print(f"Computer choose {ComputerChoose[computer]}")
if(computer==youChoice):
    print("It's draw")
else:
    if(computer==1 and youChoice==-1):
        print("You win")
    elif(computer==-1 and youChoice==0):
        print("You win")
    elif(computer==0 and youChoice==1):
        print("You win")
    elif(computer==1 and youChoice==0):
        print("You Loss")
    elif(computer==-1 and youChoice==1):
        print("You Loss")
    elif(computer==0 and youChoice==-1):
        print("You Loss")
    else:
        print("Write in small case")
