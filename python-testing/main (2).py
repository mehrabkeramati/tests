#print(28//5) --> rounded down
#days = int(input("Enter how many days you are staying:"))
#print("the total price is: ", days*500*0.7)

'''this is a long comment!
sdfkm
sdf
'''
     
"""
trip = input("Is your trip Business(B), Leisure(L) or Personal(P) ").upper()
match trip:
    case "B":
                print("Suck on my dick")
    case "L":
                print("Fuck you")
    case "P":
                print("you wanna get laid bitch!")
"""
''' password = input("Enter your password: ")
while password != "12345":
    password = input("try again: ")
print("welcome, user!")'''

"""
import os
count = int(input("how many items in the bag?"))
if count==0 :
    print("Enter a valid number")
else:
    i=0
    items = []
    names = []
    while i<count :
        n = str(input("enter the item's name: "))
        z = int(input("enter the prices: "))
        items.append(z)
        names.append(n)
        i += 1

os.system('cls')
print("prices are: ")
for i in range(len(names)):
    print(names[i],": ",items[i])

total = 0
for item in items:
    total += item

print("total expense is: ", total)    
"""

"""def Corrector(problems,solutions) :
    correct = 0
    wrong = 0
    for i in range(len(solutions)):
        if problems[i] == solutions[i]:
            correct +=1

    score = correct/len(solutions) * 100
    print("The total score is: ", score)


correct_answers = ["a","c","b","c","d","a","b"]

answers = []
while len(answers) != len(correct_answers) :
    ans = input("Enter your answesrs: ")
    answers.append(ans)

Corrector(answers,correct_answers)
"""



'''import os
os.system('cls')
counter = 0
guess = input("Guess the programming language: ")
while counter < 5 and guess !='python':
    guess = input("Guess the programming language: ")
    counter +=1

    
if guess == 'python' :
    print("congrats, it took you ",counter+1, " tries to gueess!")
'''


'''invalid = "*/!@#$%^&*()_"
password = input("enter a valid password")
for letter in password:
    if letter in invalid:
        print("not allowed", letter)'''



#AI


'''def Grade(score):
    if score<18 and score>=0:
        print("You failed")
    elif score>=18 and score<25:
        print("You passed")
    elif score>=25 and score<=30:
        print("You did great!")
    else:
        print("enter a valid grade")
        
print("welcome, press -1 to exit!")
while True:
    score = int(input("Enter the grade:"))
    if score == -1 :
        break
    Grade(score)
    '''


'''
#account dictionary
class Account:
    def __init__(self,name,id,balance):
        self.name =name
        self.id = id
        self.balance = balance
        
    def add_money(self):
        amount = int(input("Enter amount to be added: "))
        self.balance += amount
    
    def withdraw_money(self):
        amount = int(input("Enter amount to be withdrawn: "))
        if amount > self.balance:
            print("Insufficient funds")
        else:
            self.balance -= amount
    def display_balance(self):
        print("Balance: ",self.balance, "Euros.")


customer1 = Account("Mehrab",2581045922,3000)

print("Welcome, User ", customer1.id)
while True:    
    print("Press 1 to display the balance.\nPress 2 to withdraw money.\nPress 3 to add money.\nPress 0 to exit.")
    action = int(input())
    if action == 0:
        break
    elif action ==1:
        customer1.display_balance()
    elif action==2:
        customer1.withdraw_money()
    elif action == 3:
        customer1.add_money()
    else:
        print("Invalid input.")
'''



#from random import *
#randint(5,10) #generate random integer number from 5 to 10
#shuffle(something) mixes a list 
"""from time import time
timer = int(input("press 1 to start, 0 to stop"))
while timer!= 0 :
    if timer ==1:
        start=time()
    timer=int(input("press 1 to start, 0 to stop"))

end=time()
print("Duration: ", end-start)
"""
from time import *
countdown = int(input("how many seconds?"))

while countdown>0:
    print(countdown)
    countdown-=1
    sleep(1)
print("time is up!")