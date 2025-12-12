number=int(input("Enter a number: "))
if number%2==0:
    print("the number is even")
else:
    print( "the number is odd")
    height=float(input("enter your height in meters: "))
    weight=float(input("enter your weight in kg: "))
    bmi=weight/(height/100)**2
if bmi<18.4:
        print("you are underweight")
elif bmi<24.9:
        print("you have a normal weight")
elif bmi<29.9:
            print("you are overweight")
elif bmi<34.9:
                print("you are obese")
else:
    print("you are severely obese")  

num=int(input("enter a number: "))
if num>50:
    print("the number is greater than 50")
    if num%2==0:
        print("the number is also even ")
    else:
        print("the number is odd")
else:
    print("the number is less than  50")

import datetime

currenttime= datetime.datetime.now()
print("the current time is",currenttime)

import calender

print(calendar.calender(2025))
