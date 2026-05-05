from turtle import color


age = int(input("Enter your age: "))
height = float(input("Enter your height in centimeters: "))
if age >= 12 and height >= 140:
    print("you can ride the roller coaster")
else:
    print("sorry, you do not meet the requirements to ride the roller coaster")


light=(input("Enter the traffic light color (red, yellow, green): "))
match light:
    case "red":
        print("Stop")
    case "yellow":
        print("Get Ready")
    case "green":
        print("Go")
    case _:
        print("Invalid color")
        
number=int(input('Enter a number between 1 to 4: '))
match number:
    case 1:
        print("Spring")
    case 2:
        print("Summer")
    case 3:
        print("Autumn")
    case 4:
        print("Winter")
    case _:
        print("unknown")
        
username = input("enter username: ")
password = input("enter password: ")
if username == "admin" and password == "pass123":
    print("valid login")
elif username == "admin" and password == "123pass":
    print("wrong password")
elif username != "admin" and password == "pass123":
    print("wrong username")
else:
    print("invalid credentials")
    
    
age = int(input("Enter age: "))
income = int(input("Enter monthly income: "))
credit = int(input("Enter credit score: "))

if age < 21 or age > 60:
    print("Loan rejected: Age condition failed")
elif income < 30000:
    print("Loan rejected: Income condition failed")
elif credit < 700:
    print("Loan rejected: Credit score condition failed")
else:
    print("Loan Approved")
    
    
age = int(input("Enter age: "))
member = input("Do you have membership card (yes/no): ")

if age < 12:
    price = 60
elif age > 60:
    price = 100
else:
    if member == "yes":
        price = 150
    else:
        price = 200
    print("Ticket price = Rs.", price)


salary = float(input("Enter salary: "))
years = int(input("Enter years of service: "))

if years > 5:
    bonus = salary * 0.05
    print("Bonus =", bonus)
else:
    print("No bonus")
    
    
radius = float(input("Enter radius: "))

if radius > 0:
    area = 3.14 * radius * radius
    print("Area of circle =", area)
elif radius == 0:
    print("Area of circle = 0")
else:
    print("Invalid radius")
    
    
age = int(input("Enter age: "))
gender = input("Enter gender (M/F): ")
days = int(input("Enter number of days worked: "))
wage = 0

if age >= 18 and age < 30:
    if gender == 'M':
        wage = 700
    elif gender == 'F':
        wage = 750

elif age >= 30 and age <= 40:
    if gender == 'M':
        wage = 800
    elif gender == 'F':
        wage = 850

total = wage * days
print("Total wages =", total)


num = int(input("Enter a number: "))

if num % 3 == 0 and num % 5 == 0:
    print("Fizz Buzz")
elif num % 3 == 0:
    print("Fizz")
elif num % 5 == 0:
    print("Buzz")
else:
    print(num)
    