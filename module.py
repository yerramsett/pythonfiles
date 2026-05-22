# modules
'''def greetings(name):
    print("your name is",name)'''

'''a=3
b=7
print(" the sum is",a+b)'''

'''a=int(input(" a value"))
b=int(input(" b value"))
print(a*b)'''


'''details={"names":["jyothi","salma","asifa"]}'''


'''if __name__==" __main__":
    a=[10,20,30,40,50]
    a.append("code")
    a.extend("code")
    print(a)'''


'''def dummy():
    if __name__ ==" __main__":
        print("this program is run as script")
    else:
        print("this program is run as module")
dummy()'''



#math module
'''import math
print(math.pi)
print(math.pi+5)
print(math.cos(60))
print(math.pow(2,4))
print(math.sqrt(9))
print(math.floor(4.99))
print(math.gcd(4,2))
print(math.ceil(5.33))
print(math.factorial(4))'''


'''from math import pi,sqrt,log,pow
print(pi)
print(sqrt(2))
print(log(1))
print(pow(2,3))'''


# random module
# sample
'''import random
a=random.sample(range(10,40),21)
print(a)'''


# randint()
'''import random
a=random.randint(10,15)
print(a)'''


# choice()
'''import random
a=[10,20,30,40,50,60]
b=random.choice(a)
print(b)'''


# task
'''import random
while True:
    dice=int(input("enter a dice"))
    a=random.randint(1,6)
    print(a)
    option=str(input("enter the option 1.yes 2.no")
    if option=="yes":
        continue
    elif option=="n":
        break
    else:
        print("exit")'''

# calendar
'''import calendar
year=2026
month=3
print(calendar.month(year,month))'''


'''import calendar
year=2027
print(calendar.calendar(year))'''


'''import calendar
a=int(input("enter the year"))
b=int(input("enter the month"))
print(calendar.month(a,b))'''           


# datetime
'''from datetime import date
a=date.today()
print(a)'''

'''import datetime
a=datetime.datetime.now()
print(a)'''


# epoch time
'''import time
a=time.time()
print(a)


b=time.localtime(a)
print(b)


print(f"today date is {b.tm_mday}-{b.tm_mon}-{b.tm_year}")

print(f"today date is {b.tm_hour}-{b.tm_min}-{b.tm_sec}")

print(f"today date is {b.tm_wday}-{b.tm_yday}-{b.tm_isdst}")'''




'''import random
import time
for i in range(10):
    a=random.randint(1000,9999)
    print(a)
    time.sleep(2)'''





# compile()
import re
a="map cap cat dog donkey monkey maths money cash math"
b=re.compile(r"m\w\w\w") # same as print so we can use search
print(b)

# search()
c=b.search(a)
print(c)# ony print four letter word so we can use w+

d=re.search(r"m\w+",a)
print(d)# only print monk,map print so we can use findall

# findall()
e=re.findall(r"m\w+",a)
print(e) # so all m start letter print

#split()
x=re.split(r"d",a)
print(x)

y=re.split(r"\s",a)
print(y)


y=re.split(r"\S",a)
print(y)

#sub()
z=re.sub(r"maths","science",a)
print(z)


z=re.sub(r"m","k",a)
print(z)



'''a="12 14 15 22 21 11 jyothi"
b=re.search(r"\d+",a)
print(b)


a="12 14 15 22 21 11 jyothi"
b=re.findall(r"\d+",a)
print(b)

a="121415222111 jyothi"
b=re.findall(r"\D+",a)
print(b)'''






        










