# Email  Automation
import random
import math
import smtplib# simple mail transfer protocal library


digits="0123456789"
OTP=""


for i in range(6):
    OTP+=digits[math.floor(random.random()*10)]
otp=OTP+"is your otp"
msg=otp


s=smtplib.SMTP("smtp.gmail.com",587)
s.starttls()
s.login("yerramsettyjyothi2002@gmail.com","ahht guqa zkya bupz")
user="yerramsettyjyothi2002@gmail.com"
mail=input("enter the mail which you want to send otp")
s.sendmail(user,mail,msg)


while True:
    a=input("enter the otp")
    if a==OTP:
        print("otp is correct")
    else:
        print("wrong otp")


        
