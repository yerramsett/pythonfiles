# list comprehension()
'''a=["codegnan","python","course"]
print([i.upper() for i in a])'''


'''a=["vij","vzg","bng"]
print([i.title() for i in a])'''


'''a=[1,2,3,5,6,8,12,13]
print([i*i for i in a])'''


# if usage in list comprehension
'''a=[i for i in range(16) if i%2==0]
print(a)'''
    

'''a=[i**2 for i in range(21) if i%2==0]
print(a)'''


'''fruits=["banana","mango","apple","berry","kiwi","dragan"]
a=[i for i in fruits if "a" in i]
print(a)'''


'''a= [i**2 if i%2==0 else i*5 for i in range(25)]
print(a)'''

'''a=[1,2,3,4,5]
b=[5,4,3,2,1]
c=[a[i]+b[i] for i in range(5)]
c=[a[i]+b[i] for i in range(len(a))]
print(c)'''





    
