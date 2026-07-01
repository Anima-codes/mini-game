import random

computer = random.choice ([1 ,-1, 0])
youstr =  input("Enter your character: ")
yourdict = { "s":1,  "p":-1, "sr": 0}
reversedict = {1:"stone", -1:"paper",0:"scissor"}

you = yourdict[youstr]

print(f"you chose {reversedict[you]} \n computer chose {reversedict[computer]}")

if(computer == you):
    print("its a draw")

else:
    if(computer == 1 and you == -1 ):
        print("you wonn!")

    elif(computer == 1 and you == 0):
        print("you lose:(")

    elif(computer == -1 and you == 1):
        print("you lose:(")

    elif(computer == -1 and you == 0):
        print("you won!")

    elif(computer == 0 and you == 1):
        print("you won!") 

    elif(computer == 0 and you == -1 ):
        print("you lose:(") 
    else:
        print("something went wrong!")

