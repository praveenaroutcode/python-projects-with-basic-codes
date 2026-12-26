a=int(input('enter a number dear user'))
b=int(input('enter another number dear user'))
addition=a+b
subtraction=a-b
multiplication=a*b
power=a**b
division=a/b
remainder=a%b
choice=int(input('enter your choice from 1-6\n'))
if(choice==1):
    print(print("1.",addition))
elif(choice==2):
    print("2.",subtraction)
elif(choice==3):
    print("3.",multiplication)
elif(choice==4):
    print("4.",power)
elif(choice==5):
    print("5.",division)
elif(choice==6):
    print("6.",remainder)
elif(choice==7):
    print('executing bunk calculator mode just to calculate the exact 75 percent attendance')
sub=int(input('enter your subject from(1-9)'))
if(sub>=1 and sub<=9):
    total=int(input('enter your total number of classes'))
    skip=print('the no. of classes you can skip are',int(0.25*total))
else:
    print("okay let's play a game")
    import random
    com=random.randint(1,100)
    while True:
        hum=int(input('enter any number from 1 to 100 player'))
        if(hum==com):
            print('!!!!congratulations you have won!!!!')
            print("😁😁😁😁😁😁")
            break
        elif(hum>com):
            print("okay just go a little bit lower!!")
        elif(hum<com):
            print("okay just go a little bit higher!!")