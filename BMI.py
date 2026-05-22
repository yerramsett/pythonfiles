while True:
    weight=float(input("enter a weight"))
    height=float(input("enter a height"))
    meter=height*0.3078
    BMI=weight/(meter*meter)
    if BMI<=18.5:
        print("under weight")
    elif BMI>=18.5 and BMI<=24.9:
        print("normal weight")
    elif BMI>=25 and BMI<=29.9:
        print("over weight")
    else:
        print("obisity")

    
