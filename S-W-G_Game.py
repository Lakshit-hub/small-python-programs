#SNAKE , WATER & GUN GAME
# ROCK , PAPER & SCISSOR GAME

import random
print("="*42)
print("||                                      ||")
print("||        SNAKE-WATER-GUN GAME          ||")
print("||              !start!                 ||")
print("||                                      ||")
print("="*42)
print("          Choose among them :-\n🐍 SNAKE : s\n💧 WATER : w\n🔫 GUN : g")


# Ask if user wants to continue
while True:
    continue_choice = input("\nDo you want to play? (yes/no): ").strip().lower()
    print("\n")
    if continue_choice in ['yes', 'y']:
        youstr = input("Enter your choice:").strip().lower()
        while True:
            if youstr in ["s","g",'w']:
                #game engine#
                computer = random.choice([-1,0,1])
                print("\n")
                youDict = {"s":1,"w":-1,"g":0}
                you = youDict[youstr]
                reverseDict = {0: "GUN 🔫", 1: "SNAKE 🐍", -1: "WATER 💧"}


                print(f"Computer chose : {reverseDict[computer]}")
                
                print(f"You chose : {reverseDict[you]}")
                print("\n")
                
                if(computer == you):#nested if
                    print("⚔️ Draw!⚔️")
                else:
                    if(computer ==-1 and you == 1):
                        print("🎉You win!🎉")
                    elif(computer ==-1 and you == 0):
                        print("You Lose!")

                    elif(computer == 1 and you ==-1):
                        print("You lose!")
                    elif(computer ==1 and you == 0):
                        print("🎉You win!🎉")

                    elif(computer ==0 and you == -1):
                        print("You lose!")
                    elif(computer ==0 and you == 1):
                        print("🎉You win!🎉")

                    else:
                        print("something went wrong!")
                break
            elif(youstr in ["no", "n"]):
                break
            else:
                print("Please enter choice among them :-\n🐍 SNAKE : s\n💧 WATER : w\n🔫 GUN : g")
                youstr = input("Enter your choice:").strip().lower()


        

    elif continue_choice in ['no', 'n']:
        print("Goodbye!")
        break
    else:
        print("Please enter 'yes' or 'no'.")



"""
1 for snake(s)🐍
0 for gun(g)🔫
-1 for water(w)💧
"""
'''
#game engine#
computer = random.choice([-1,0,1])
youstr = input("Enter your choice:")
youDict = {"s":1,"w":-1,"g":0}
you = youDict[youstr]
reverseDict = {0: "GUN 🔫", 1: "SNAKE 🐍", -1: "WATER 💧"}


print(f"Computer chose : {reverseDict[computer]}")
print(f"You chose : {reverseDict[you]}")
'''
'''
#simple if-elif-else ladder
if(computer ==-1 and you == 1):
    print("You win!")
elif(computer ==-1 and you == 0):
    print("You Lose!")
elif(computer ==-1 and you == -1):
    print("Draw!")

elif(computer == 1 and you ==-1):
    print("You lose !")
elif(computer ==1 and you == 0):
    print("You win!")
elif(computer ==1 and you == 1):
    print("Draw!")

elif(computer ==0 and you == -1):
    print("You lose!")
elif(computer ==0 and you == 1):
    print("You win!")
elif(computer ==0 and you == 0):
    print("Draw!")

else:
    print("something went wrong!")

OR

if(computer == you):#nested if
    print("Draw!")
else:
    if(computer ==-1 and you == 1):
        print("You win!")
    elif(computer ==-1 and you == 0):
        print("You Lose!")

    elif(computer == 1 and you ==-1):
        print("You lose !")
    elif(computer ==1 and you == 0):
        print("You win!")

    elif(computer ==0 and you == -1):
        print("You lose!")
    elif(computer ==0 and you == 1):
        print("You win!")

    else:
        print("something went wrong!")
'''