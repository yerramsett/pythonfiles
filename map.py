# map
'''a=[2,6,8,10,12,20,30,40]
b=[11,3,18,7,9,15,25,40]
c=list(map(max,a,b))
print(c)


d=list(map(min,a,b))
print(d)'''

'''a=input("data1")
b=input("data2")
print(a+b)'''


'''a,b=input("enter the names").split(" ")
print(a+b)'''


'''a,b=[x for x in input("names").split(",")]
print(a+b)'''


'''a,b=map(int,input("enter the values").split(","))
print(a+b)'''

'''a=list(map(int,input("enter the values").split(",")))
print(a)'''

'''a=tuple(map(int,input("enter the values").split(",")))
print(a)'''


'''a=set(map(int,input("enter the values").split(",")))
print(a)'''

a=input("enter the key and values")
b=dict(i.split(":") for i in a.split(" "))
print(b)
