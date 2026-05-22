# while loop

'''a=10
while a>1:
    print(a)'''


'''a=10
while a>1:
    print(a)
    a=a-1'''

'''a=10
while a>1:
    a=a-1
    print(a)'''


'''a=1
while a<20:
    print(a)
    a=a+1'''
    
'''a=5
while a<15:
    print(a)
    a+=1'''

'''a=5
while a<15:
    print(a)
    a+=1'''

# range
'''for i in range(10):
    print(i)'''


'''for i in range(3,30,3):
    print(i,end=" ,")'''

'''for i in range(2,20,2):
    print(i)'''

'''for i in range (0,50,5)
print(i)'''

#while True:
'''
    marks=int(input("enter a marks"))
    if marks in range(91,101):
        print("gradeA")
    elif marks in range(81,91):
        print("gradeb")
    elif marks in range(71,81):
        print("gradec")
    elif marks in range(50,71):
        print("graded")
    else:
        print("fial")'''
   
'''while True:
        for i in range(1,201):
                print(i,end=",")
                while i%2==0:
                    print("even num")'''
             
            
'''for i in range(1,50):
     if i%5 == 0:
         print(i)'''
        




'''start = int(input("Enter start number: "))
end = int(input("Enter end number: "))

print("Even numbers using while loop:")
i = start
while i <= end:
    if i % 2 == 0:
        print(i)
    i += 1'''

'''for i in range(1,201):
    i=1
    while i<=200:
        if i%2 ==0:
            print(i)
        i +=1  '''  
            

    

# break:
'''a=10
while a>1:
    print(a)
    a=a-1
    if a==5:
        break'''



'''a=10
while a>1:
    a=a-1
    print(a)
    if a==5:
        break'''

'''for i in range(20):
    if i==10:
        break
    print(i)'''

'''a="python"
for i in a:
    if i=="h":
        break
    print(i)'''


'''a=10
while a>1:
    a=a-1
    if a==5:
        break'''


# continue:
'''a=20
while a>5:
    print(a)
    a=a-1
    if a==11:
        continue'''

'''a=20
while a>5:
    a=a-1
    if a==11:
        continue
    print(a)'''

'''for i in range(15):
    if i==7:
        continue
    print(i)'''


'''a="code"
for i in a:
    if i=="d":
        continue
    print(i)'''

'''a="codegnan"
for i in a:
    if i=="h":
        continue
    print(i)'''

# pass
'''a=15
while a>3:
    print(a)
    a=a-1
    if a==7:
        pass'''






# ATM application:
while True:
    account=100000
    password=1234
    card="c"
    card=str(input("insert the card"))
    password=int(input("enter the password"))
    if card=="c":
        print("welcome pooja")
        if password==1234:
            print("choise the option")
            option=int(input("enter the option"))
            if option==1:
                print("balance")
            elif option==2:
                amount =int(input("enter the withdraw:"))
                print("withdrawel")
    rem_balance=account-amount
    print("remaining balance",rem_balance)

                            
                        
                 
                
        



            
        
        
            

        

        
        
        


    
    
    




    

 

        
      
    

    


                                

                        
                

                

    
    
