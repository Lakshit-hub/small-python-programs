import random 
print("="*45)
print("||                                         ||")
print("||        ROCK-PAPER-SCISSOR GAME          ||")
print("||               !start!                   ||")
print("||                                         ||")
print("="*45)
print("             Choose among them :-\n🪨 ROCK : r\n📄 PAPER : p\n✂️ SCISSOR : v")


# Ask if user wants to continue
while True:
    continue_choice = input("\nDo you want to play? (yes/no): ").strip().lower()
    print("\n")
    if continue_choice in ['yes', 'y']:
        youstr = input("Enter your choice:").strip().lower()
        while True:
            if youstr in ["r","p",'v']:
                #game engine#
                computer = random.choice([-1,0,1])
                print("\n")
                youDict = {"r":1,"p":-1,"v":0}
                you = youDict[youstr]
                reverseDict = {0: "SCISSOR ✂️", 1: "ROCK 🪨", -1: "PAPER 📄"}


                print(f"Computer chose : {reverseDict[computer]}")
                
                print(f"You chose : {reverseDict[you]}")
                print("\n")
                
                if(computer == you):#nested if
                    print("⚔️ Draw! ⚔️")
                else:#(computer - you : result do contain a pattern , so you can make this code short)
                    if(computer ==-1 and you == 1):#-2
                        print("You Lose!")
                    elif(computer ==-1 and you == 0):#-1
                        print("🎉You win!🎉")

                    elif(computer == 1 and you ==-1):#2
                        print("🎉You win!🎉")
                    elif(computer ==1 and you == 0):#1
                        print("You lose!")

                    elif(computer ==0 and you == -1):#1
                        print("You lose!")
                    elif(computer ==0 and you == 1):#-1
                        print("🎉You win!🎉")

                    else:
                        print("something went wrong!")
                break
            elif(youstr in ["no", "n","quit","exit","Quit","Exit","EXIT","QUIT","NO"]):
                break
            else:
                print("Please enter choice among them :-\n🪨 ROCK : r\n📄 PAPER : p\n✂️ SCISSOR : v")
                youstr = input("Enter your choice:").strip().lower()


        
    elif continue_choice in ['no', 'n']:
        print("--------Goodbye!--------")
        break
    else:
        print("Please enter 'yes' or 'no'.")
# thank you for playing the game!
