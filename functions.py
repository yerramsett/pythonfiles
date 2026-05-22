'''a=10
b=20
print("the sum is,a+b")
print("the diff is,a-b")
print("the product is,a*b")'''


'''def calculate(a,b):
    print("the sum is",a+b)
    print("the diff is",a-b)
    print("the product is",a*b)
calculate(10,20)
calculate(100,200)
calculate(1000,2000)'''


'''def calculate(a,b):
    print("the modules is",a%b)
    print("the power is",a**b)
    print("the intdivision is",a//b)
calculate(10,20)
calculate(100,200)
calculate(1000,2000)'''


'''def add(a,b):
    c=a+b
    print(c)
add(5,7)  '''


'''def add():
    a=int(input("a value"))
    b=int(input("b value"))
    print(a+b)
add()'''




'''def fullname():
    fname=input("first name")
    lname=input("last name")
    print((fname+" "+lname).title())
fullname()'''






# recursive function
'''def add():
    a=int(input("a value"))
    b=int(input("b value"))
    print(a+b)
    add()
add()'''

# print vs return
'''def cal (a,b):
    c=a+b
    d=a-b
    e=a*b
    print(c)
    print(d)
    print(e)
cal(2,3)'''

'''def mul(a,b):
    print(a*b)
mul(3,4)'''



'''def mul(a,b):
    return a*b
print(mul(3,4))'''


'''def add(a,b):
    option=int(input("enter th option"))
    print(a+b)
    option=int(input("enter th option"))
    print(a-b)
    option=int(input("enter th option"))
    print(a*b)
add(2,4)'''



'''def add(a,b):
    option=int(input("enter th option "))
    print(a+b)
    option=int(input("enter th option"))
    print(a-b)
    option=int(input("enter th option"))
    print(a*b)
add(2,4)'''



# keyword and positional arguments
'''def Details(id,name,mailid):
    id=10
    name="pooja"
    mailid="pooja@gamil.com"
    print(id,name,mailid)
Details(id="id",name="name",mailid="mailid")

def Details(id,name,mailid):
    print(id,name,mailid)
Details(id="id",name="name",mailid="mailid")
Details(id=10,name="pooja",mailid="pooja@gamil.com")
    
Details(10,"mahathi","m@gamil.com")
Details("anusha","a@gamil.com",10)
Details(mailid="s@gamil.com",id=10,name="siri")'''






'''def Emp(name,salary,designation):
    name="jyothi"
    salary=30000
    designation="python developer"
    print(name,salary,designation)
Emp(name="name",salary="salary",designation="designation")


def Emp(name,salary,designation):
    print(name,salary,designation)
Emp(name="name",salary="salary",designation="designation")
Emp(name="jyothi",salary="30000",designation="python developer")'''




'''Emp("python developer","jyothi",30000)
Emp("jyothi",30000,"python developer")
Emp(designation="python developer",name="jyothi",salary=30000)'''





# *arguments
'''a=[1,2,3,4,5,6]
print(a)
print(*a)'''



'''b={"name":"pooja","year":2026}
print(*b)'''


'''a="codegnan"
print(a)
print(*a)'''

'''a,b,c=2,3,4
print(a)
print(b)
print(c)'''


'''a,*b,c=2,3,4,5,7,8,9,10
print(a)
print(*b)
print(c)'''

'''a,b,c="python"
print(a)
print(b)
print(c)'''# error


'''a,b,c="pyt"
print(a)
print(b)
print(c)'''


# variables length arguments
'''def check(*a):
    print(a)
    print(type(a))
check()
check(2,3,4,5,6,7)
b=[5,6,7,8,9]
check(*b)
c={3,4,5,6,7,}
check(*c)
d={"year":2026,"month":2}
check(*d)'''

# functions using loops and conditions
'''def check1(*a):
    d=2
    print(a)
    print(type(a))
    for i in a:
        d=d+i
        print(d)
check1()
check1(2,3,4,5,6)
check1(2,3,4.2,1.2)
check1(1,2,3,4,3.5,"pooja")'''

        
'''def check(*a):
    print(a)
    print(type(a))
check(10)'''

'''def check1(*a):
    d=2
    print(a)
    print(type(a))
    for i in a:
        if type(i) in (int,float):
            d=d+i
            print(d)
        
check1()
check1(2,3,4,5,6)
check1(2,3,4.2,1.2)
check1(1,2,3,4,3.5,"pooja")'''

# kwargs(**)
'''def details(**a):
    print(a)
    print(type(a))
details()
d={"idnos":[10,20,30],
   "names":["sweety","honey","cuty"],
   "cites":["vja","hyd","vzg"]}
details(**d)'''

def details(**a):
    print(a)
    print(type(a))
    for i in a:
        print(i)
    for  i in a.keys():
        print(i)
    for i in a:      
        print(a[i])
    for  i in a:
        print(i,a[i])
    for i in a.items():
        print(i)
details()

'''d={"idnos":[10,20,30],
   "names":["sweety","honey","cuty"],
   "cites":["vja","hyd","vzg"]}
details(**d)'''



#both * and **usage
'''def final(*a,**b):
    d=3
    print(a)
    print(b)
    print(type(a))
    print(type(b))
    for i in a:
        d=d+i
        print(d)
    for i,j in b.items():
        print("key is",i)
        print("value is",j)
final()
data=(2,3,4,5,6.2)
final(*data)
details={"idnos":[10,20,30],
         "names":["sweety","honey","cuty"],
         "cites":["vja","hyd","vzg"]}
final(**details)'''


# global local variables
'''a=2
def check():
    print("inside value is",a)
check()
print("outside value is",a)'''


'''a=4
b=7
def check2():
    a=10
    print("inside value is",a)
    a=15
    print("updated value is",a+5)
    b=13
    b=b+a
    print("value of b is",b)
check2()
print("a value is",a)
print("b value is",b)'''
    

'''a=6
def final():
    global a
    print("inside value is",a)
    a=15
    print("updated value is",a)
    global b
    b=20
    b=b+a
    print("value of b is",b)
final()
print("a value is",a)
print("b value is",b)'''

# geneartors
'''a=[i for i in range(16)]
print(a)
print(type(a))'''


'''a=(i**2 for i in range(21))
print(a)
print(list(a))
print(type(a))'''

'''a=(i**2 for i in range(21))
print(a)
print(tuple(a))
print(type(a))'''


'''a=(i**2 for i in range(21))
print(a)
print(set(a))
print(type(a))'''

# yield
'''a,b=[int(x) for x in input("enter the values").split(",")]
def check(a,b):
    while a<b:
        yield a
        a=a+1
        yield a
print(*check(a,b))'''


'''def mygen():
   # return "python"
   # return "java"
   # return "c"
    return "python","java","c"
print(*mygen())'''




'''def mygen():
    yield "vja"
    yield "hyd"
    yield "vzg"
print(*mygen())'''


#build in functions
'''#min
print(max(2,3,4,5,6,7))

#min
print(min(2,3,4,5,6,7))

#sum
a=(2,3,4,5,6,7)
print(sum(a))'''


# eval()
'''a=int(input("a value"))
b=int(input("b value"))
print(a+b)'''

'''a=float(input("a value"))
b=float(input("b value"))
print(a+b)'''

'''while True:
    a=eval(input("a value"))
    b=eval(input("b value"))
    print(a+b)'''


# enumerate()
'''names=["mahathi","suvarna","jyothi"]
for i in range(len(names)):
    print(i,names[i])'''
    
'''b=["mahathi","sumarna","jyothi"]
b=list(enumerate(b))
print(b)'''

'''a=input("fname")
b=input("lname")
c=lambda a,b:(a+" "+b).title()
print(c(a,b))'''


'''a,b=[x for x in input("enter the names").split(",")'''

# filter
#a=[10,30,50,75,67,94,12,16]
'''if a%2==0:
    print(a) # error'''

'''for i in a:
    if i%2==0:
        print(i)'''




        














     
     










    












      

        
    





























    


                     


                     
    






    
    

    

    









    
    
    
    
    
    
    




















        

      
