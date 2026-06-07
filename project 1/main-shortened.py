import random
'''
1 for snake 
-1 for water 
0 for gun
'''

computer =random.choice([-1,0,1])
youstr =input("Enter your choice:")
youDict = {"s":1,"w":-1,"g":0}
reverseDict = {1:"snake",-1:"water",0:"gun"}

you = youDict[youstr]

# by now we have 2 numbers (variables), you and computer 

print(f" you chose {reverseDict[you]}\nComputer chose {reverseDict [computer]}")

if(computer == you):
    print("It,a draw")

else:
    if((computer - you ) ==-1 or (computer - you ) == 2):
        print("You lose!")

    else:
        print("You win !")    



# the below logic is written on the basics of he value of computer - you
'''
if(computer == -1 and you == 1): (computer - you) -2
        print("You win !")

    elif(computer == -1 and you == 0):  (computer - you) -1
        print("You Lose!")

    elif(computer == 1 and you == -1): (computer - you)  2
        print("You lose! !")
    
    elif(computer == 1 and you == 0): (computer - you)  1
        print("You win !")

    elif(computer == 0 and you == -1): (computer - you)  1
        print("You win !")

    elif(computer == 0 and you == 1):  (computer - you) -1
        print("You win !")

    else:
        print("Something went wrong!")    
'''        