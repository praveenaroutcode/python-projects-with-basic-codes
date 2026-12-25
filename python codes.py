#HELLO FIRST I'M GONNA SOLVE SOME BASIC QUESTIONS AND WRITE IT'S CODE
#VARIABLES,DATATYPES,INPUT ETC.

#Qs1. print your name,branch and one thing you wanna built with AI
name=print("praveena Rout")
branch=print("cse AI/ML")
built_AI=print('so basically I wanna built an Hackathon practice platform where student could built an experience how a real world hackathon compete looks like as one of my ML projects')

#Qs2.ask the user to print two numbers and print their sum,difference and product
num_1=int(input('enter 1st number ear user'))
num_2=int(input('enter 2nd number ear user'))
print("the sum is",num_1+num_2)
print("the difference is",num_1-num_2)
print("the product is",num_1*num_2)

#Qs3.Ask for a temperature and print it in farenheit F=c*9/5+32
celcius=float(input("enter the temeprature dear user"))
farenheit=1.8*celcius+32
print("farenheit is",farenheit)

#Qs4.Store your name,age and height in variables and print the type() of each
name=print("praveena Rout")
print(type(name))
age=18
print(type(age))

#DECISIONS AND LOOPS
#Qs1.Ask for a number from user and print to know if its odd or even
n=int(input("enter any number dear user"))
if(n%2==0):
    print('yeah the number is even')
else:
    print("no the number entered is odd")

#Qs2.print the multiplication table of a number the user entered
number=int(input("enter any number you want dear user"))
for i in range(1,11):
    print(number*i)
#second method to do this question
num_num=int(input("enter a number you want dear user"))
i=1
while i<=10:
    print(num_num*i)
    i+=1

#Qs3.find sum of all natural numbers from 1 to n
num_n=int(input("enter the number you want to find the sum"))
sum=0
for num_n in range(num_n+1):
    sum+=num_n
    print("so the sum is",sum)
# using while loop
num_num_num=int(input("enter the number you wanna find the sum of"))
sum=0
i=1
while i<=num_num_num:
    sum+=i
    i+=1#here I did one error earlier I didn't mentioned i+=1 that's why an infinite loop created
    print("the sum is",sum)

#FUNCTION AND RECURSIONS AND FILE I/O
