
# a classs contains atributes and methods or variables or functions that can be manupulated the data
# An object is an innistaed of a class
# methods are functions defined or inside  the body of the function
# A class blue print of an object

# oops syntax
'''class classname():
    name="pooja"
    age=27
    place="vij"
    def fname(self):
        print(statements....)



a=classname()
print(dir(a))
a.fname()'''



#class declaration
'''class Details():
    name="pooja"
    age=27
    place="vij"
    def Display(self): 
        print(self.name,self.age,self.place)

a=Details()
print(dir(a))
a.Display()'''



# object instantiation
'''class Details():
    def Data(self,name,age,place):
        self.name=name
        self.age=age
        self.place=place
    def display(self): #it can only take one details
        print(self.name,self.age,self.place)

a=Details() 
print(dir(a))
a.Data("jyothi",21,"vij")
a.display()

b=Details()# we use take so many details
b.Data("likitha",22,"vja")
b.display()     '''                


# Task
'''class Details():
     def Data(self,emp,salary,place):
         self.emp=emp
         self.salary=salary
         self.place=place
     def display(self):
         print(self.emp,self.salary,self.place)

a=Details()
print(dir(a))
a.Data(1426,30000,"vij")
a.display()'''


# object initialization
'''class Details():
    # create a constructor
    def __init__(self,name,age,place):
        self.name=name
        self.age=age
        self.place=place
    def display(self): 
        print(self.name,self.age,self.place)
       

a=Details("jyothi",22,"vja")
print(dir(a))
a.display()'''



#input user
'''class Details():
    # create a constructor
    def __init__(self,name,age,place):
        self.name=name
        self.age=age
        self.place=place
    def display(self):
        print(self.name,self.age,self.place)
       

a=Details(input("name"),int(input("age")),input("place"))
print(dir(a))
a.display()'''


# difference b/w _ and __
#we general using for pravate variables ,that means we use double underscore for a variable our python interpreter theats with a  special variable in order
#to avoid name conflex with methods and inner class.


'''class Employee():
    def __init__(self):
        self.name="pooja"
        self._mailid="pooja@codegnan.com"
        self.__salary=10000# private variable
        

a=Employee()
print(dir(a))
print(a.name)
print(a._mailid)
print(a._Employee__salary)'''



#2 class take
'''class Employee1():
    def __init__(self):
        self.name="pooja"
        self._mailid="pooja@codegnan.com"
        self.__salary=10000# private variable


class Employee2():
    def __init__(self):
        self.name="jyothi"
        self._mailid="pooja@codegnan.com"
        self.__salary=10000# private variable        

a=Employee1()
print(dir(a))
print(a.name)
print(a._mailid)
print(a._Employee1__salary)


a=Employee2()
print(dir(a))
print(a.name)
print(a._mailid)
print(a._Employee2__salary)'''


# Another method but only one class
'''class Details():
    def Data(self,name,mailid,salary):
        self.name=name
        self.mailid=mailid
        self.salary=salary
    def display(self): #it can only take one details
        print(self.name,self.mailid,self.salary)

a=Details() 
print(dir(a))
a.Data("jyothi","jyothi@gmail.com",30000)
a.display()

b=Details()# we use take so many details
b.Data("likitha","likitha@gmail.com",12000)
b.display()    '''



#polymorphism
#opeartor overloading
'''a=4;b=8
print(a+b)
print(a.__add__(b))
print(a.__add__(4))
print(a.__sub__(3))
print(a.__mul__(9))
#print(a.__div__(2))error
print(a.__pow__(2))
print(a.__ge__(5))
print(a.__le__(7))
a=[1,2,3,4,5,6,7,];b=[5,6,7,8,9,10]
print(a+b)
print(a.__add__(b))
print(a.__getitem__(3))
print(a.__getitem__(4))

a="python";b="course"
print(a.__add__(" "+b))
print("pooja".__add__(" "+b))'''


# operator overriding
'''class A():
    def __init__(self,a):
        self.a=a
    def __add__(self,value):
        return self.a*value.b
class B():
    def __init__(self,b):
        self.b=b

X=A(5)
Y=B(10)
print(X+Y)'''

# method overloading
'''class New():
    def sum(self,a=None,b=None,c=None):
        if a!=None and b!=None and c!=None:
            print("the sum is",a+b+c)
        elif a!=None and b!=None:
            print("the product is",a*b)
        else:
            print("program ends")

x=New()
x.sum()
x.sum(3,4)
x.sum(4,5,3)'''


'''class New():
    def sum(self,a=3,b=4,c=5):
        if a!=3 and b!=4 and c!=5:
            print("the sum is",a+b+c)
        elif a!=3 and b!=4:
            print("the product is",a*b)
        else:
            print("program ends")

x=New()
x.sum()
x.sum(2,3)
x.sum(4,5,6)'''

# method overriding
'''class Animal():
    def speak(self):
        print("animal can make sounds")
class Dog():
    def speak(self):
        print("Dog can barks")
a=Animal()
b=Dog()
a.speak()
b.speak()'''




'''class Bike():
    def colour(self):
            print(" The bike colour red")
        
class car():
    def model(self):
        print("The car model tata")

a=Bike()
b=car()
a.colour()
b.model()'''


# inheritance:data accessing from parents to child
# signal inheritance:
# bank sector example:
'''class RBI(): #parent class
    cash=100000
    @classmethod
    def avaliable_cash(cls):
        print("avaliable_cash is",cls.cash)
        print("avaliable_cash is",RBI.cash)
        
class SBI(RBI):#child-1
    pass
class HDFC(RBI):#child-2
    cash=50000
    def new_cash(cls):
        print("new cash is",cls.cash+cls.cash)
        print("new cash is",cls.cash+cls.cash)
a=HDFC()
a.avaliable_cash()
a.new_cash()'''

#multiple inheritance
'''class father():
    def weight(cls):
        print("weight is 78 kgs")
        
class mother():
    def height(cls):
        print("height is 78 kgs")
        
class kid(father,mother):
    def DOB(cls):
        print("just born..............")
        
c=kid()
c.weight()
c.height()
c.DOB()'''




#multi-level inheritance
'''class grandparent():
    def land(self):
        print("5 acres")
class parent(grandparent):
    def house(self):
        print("100 sqft")
class child(parent):
    def vehicle(self):
        print("bike")

a=child()
a.land()
a.house()
a.vehicle()'''



#The super function is used to call methods from parent class inside class child class it's helps in method overding changing and aviods directly parent class
#super()
'''class parent():
    def __init__(self,name):
        self.name=name
        print("parent constructor")
class child(parent):
    def __init__(self,name,age):
        super().__init__(name)
        self.age=age
        print("child constructor")
        
a=child("jyothi",21)
print(a.name)
print(a.age)'''

#Encapsulation
#combine multiple units into sigle units is none it as a encapsulation 1.public data 2.protect data 3.private data

# 1.public data
'''class parent():
    publicdata=10
    def publicmethod1(self):
        print(self.publicdata)
class child(parent):
    def publicmethod2(self):
        print(self.publicdata)

obj1=parent()
obj2=child()
obj1.publicmethod1()
obj2.publicmethod2'''
 


#2._protecteddata
'''class parent():
    _protecteddata=100
    def method1(self):
        print(self._protecteddata)
class child(parent):
    def method2(self):
        print(self._protecteddata)
        
obj1=parent()
obj2=child()
obj1.method1()
obj2.method2()
print(obj1._protecteddata)
print(obj2._protecteddata)'''

#3.private data
'''class parent():
    __privatedata="jyothi"
    def method1(self):
        print(self.__privatedata)
class child(parent):
    def method2(self):
        print(self._parent__privatedata)
obj1=parent()
obj2=child()
obj1.method1()
obj2.method2()'''


# Abtraction
#Hiding unnessarry informatiom is called abtraction
#if a class contain one or more than one abtraction methods
#if a method is declare without implemention it is called abtraction method

'''class A():
    def method(self):
        pass
obj1=A()
obj1.method()

class A():
    def method(self):
        print("python")
obj1=A()
obj1.method()'''


'''from abc import ABC,abstractmethod
class A(ABC):
    @abstractionmethod
    def method1():
        print("python course")
obj1=A()
obj1.method()'''

'''from abc import ABC,abstractmethod
class A(ABC):
    @abstractmethod
    def method1(self):
        pass
    def method2(self):
        print("method2 is implemented")
    @abstractmethod
    def method3(self):
        pass
class B(A):
    def method1(self):
        print("method1 is implemented")
    def method3(self):
        print("method3 is implemented")

obj1=B()
obj1.method1()
obj1.method2()
obj1.method3()'''




#oops project
'''class Addcontact:
    contacts = {}  # Shared dict: name -> {'mobile': ..., 'email': ...}
    
    def contact1(self):
        self.name = input("Enter name: ")
        self.mobileno = int(input("Enter mobile number of 10 digits: "))
        self.email = input("Enter email: ")
        # APPEND TO DICT THIS WAY:
        Addcontact.contacts[self.name] = {'mobile': self.mobileno, 'email': self.email}
        print("Contact added!")

class Updatecontact(Addcontact):
    def contact2(self):
        namec = input("Enter name for verification: ")
        if namec in Addcontact.contacts:  # Check in dict
            self.newmobileno = int(input("Enter new mobile number: "))
            Addcontact.contacts[namec]['mobile'] = self.newmobileno  # Update nested
            print("Updated mobile: ", self.newmobileno)
            print("Contact updated!")

class Listofcontact(Addcontact):
    def contact3(self):
        if not Addcontact.contacts:
            print("No contacts.")
            return
        print("Contacts:")
        for name, details in Addcontact.contacts.items():  # Loop dict
            print(f"Name: {name},\n Mobile: {details['mobile']},\n Email: {details['email']}")
class Deletecontact():
    def _init_(self):
        namec = input("Enter name to delete: ")
        if namec in Addcontact.contacts:
            del Addcontact.contacts[namec]
            print("Deleted.")
        else:
            print("Not found.")
        

def main():
    print("Contact based system ")
    while True:
        print("1. Add contact\n2. Update contact\n3. List of contacts\n4. Delete contact\n5. Exit")
        ch = int(input("Choose an option: "))
        
        if ch == 1:
            a = Addcontact()
            a.contact1()
            print(a.name, a.mobileno, a.email)
        elif ch == 2:
            b = Updatecontact()
            b.contact2()
        elif ch == 3:
            c = Listofcontact()
            c.contact3()
        elif ch == 4:
            namec = input("Enter name to delete: ")
            if namec in Addcontact.contacts:
                del Addcontact.contacts[namec]
                print("Deleted.")
            else:
                print("Not found.")
            Deletecontact()
            
        elif ch == 5:
            break


if __name__ == "__main__":
    main()'''


    
    



'''class Student:
    name="chandrika"
    place="vij"
    age=20

obj=Student()
print(obj.name)

my_obj=Student()
my_obj.name="suvaran"
print(my_obj.name)'''


'''class Newphone:
    name="oppo"
    data="4gb"
    cost=15000
    
obj=Newphone()
print(obj.data)

newdata=Newphone()
newdata.data="5gb"
print(newdata.data)'''


class Mobile():
    name="oppo"
    data="4gb"
    cost=1500
    
    
    def Details(self):
        print(self.name)
        print(self.cost)

obj=Mobile()
obj.Details()



class Theater():
    name="jyothi"
    age="20"

    def Details(self):
         print(self.name)
         print(self.age)

obj=Theater()
obj.Details()


class Institutedetails():
    name="codegnan"
    students=500
    location="vij"
    batches=30

    def Details(self):
        print(self.name)
        print(self.students)
        print(self.location)
        print(self.batches)
        
obj=Institutedetails()
obj.Details()































    



















