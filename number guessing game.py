import random
com=random.randint(1,100)#it generates a integer between 1 and 100 it stores in the computer's memory we don't know the value
while True:
    hum=int(input("enter a number between 1 to 100\n"))
    if(hum==com):
        print("ohhh woww player you've won!!")
        print("😁😁😁😁😁")
        break
    elif(hum>com):
        print("ohh no player you've guess it higher move to lower!")
    elif(hum<com):
        print("no you've guessed it too low move to higher value!")