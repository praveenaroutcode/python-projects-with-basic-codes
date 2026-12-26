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
#Qs1.write a function is even_(n)that return true or false
def even_odd(n):
    if(n%2==0):
        print("the number is even")
    else:
        print("no the number is odd")
print(even_odd(4))
#Qs2.write a function of max_of_three(a,b,c) without using built_in (max)
def max_of_three(a,b,c):
    if(a>b and a>c):
        print("first one is the greatest")
    elif(b>a and b>c):
        print("second one is the greatest")
    elif(c>a and c>b):
        print("the third one is the greatest")
    elif(a==b and a==c):
        print("we cannot find any greatest integer among the three")

#LISTS,DICTIONARIES AND MORE
#Qs1.Store the marks of 5 subjects in a list and print the average,highest and lowest
marks_ML_Maths=int(input("enter your marks"))
marks_DSA=int(input("enter your marks"))
marks_Prosject=int(input("enter your marks"))
marks_GenAI=int(input("enter your marks"))
marks_cyber=int(input("enter your marks"))
marks=[marks_ML_Maths,marks_DSA,marks_Prosject,marks_GenAI,marks_cyber]
highest_mark=max(marks)
print("the highest mark is",highest_mark)
lowest_mark=min(marks)
print("the lowest marks is",lowest_mark)
average=(marks_ML_Maths+marks_DSA+marks_Prosject+marks_GenAI+marks_cyber)/5
print("the average your marks is",average)

#Qs2.Make a dictionary of 4 friends and their favourite programming language and print them niceley
friends_languages={
    "Praveena":"python",
    "Riya":"C++",
    "Swara":"Ruby",
    "Ritu":"Java"
}
print(friends_languages)

#Qs3. print how many times each word appears in a sentence
sentence=str(input("enter any sentence\n"))
print(sentence.count("hii"))

#Qs4. use list comprehension to get all the even numbers from 1 to 50
even_list=[i for i in range(1,51) if i%2==0]
print(even_list)

#OOPS
#Qs1. create a bank account class with deposit() and show_balance().Don't allow withdrawing more than balance

class BankAccount():
    def __init__(self,name,deposit,show_balance,withdraw):
        self.name=name
        self.deposit=deposit
        self.show_balance=show_balance
        self.withdraw=withdraw
    def withdraw_money(self,rupees):
        if(rupees>=0 and rupees<=self.show_balance):
            current_balance=self.show_balance-rupees
            print("yeah the transaction is possible and the amount after this",current_balance)
        else:
            print("no the transaction is not possible")
A1=BankAccount("rahul kumar",45000,560000,34050)
print(A1.name,A1.deposit,A1.show_balance,A1.withdraw)
print(A1.withdraw_money(34050))

#Qs2. create a rectangle class with area and perimeter methods

class Rectangle:
    def __init__(self,length,breadth):
        self.length=length
        self.breadth=breadth
    def area(self):
        area=self.length*self.breadth
        print('so the perimeter is',area)
    def perimeter(self):
        perimeter=2*(self.length+self.breadth)
        print('so the perimeter is',perimeter)
R1=Rectangle(34,678)
print(R1.length,R1.breadth)
print(R1.area())
print(R1.perimeter())

#Qs3. Make 3 student objects store them in a list and print each student's name and skills using a loop
class Student:
    def __init__(self,student_1,student_2,student_3):
        self.student_1=student_1
        self.student_2=student_2
        self.student_3=student_3
S1=Student("veena","Riya","Tanisha")
print(S1.student_1,S1.student_2,S1.Student_3)
student_list=[S1.student_1,S1.student_2,S1.student_3]
class Skills:
    def __init__(self,skills_1,skills_2,skills_3):
        self.skills_1=skills_1
        self.skills_2=skills_2
        self.skills_3=skills_3
SK1=Skills("Machine learning engineering","cyber security","web development")
print(SK1.skills_1,SK1.skills_2,SK1.skills_3)
list_skills=[SK1.skills_1,SK1.skills_2,SK1.skills_3]
