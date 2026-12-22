weight =(float(input("წონა = ")))
height =(float(input("სიმაღლე = ")))

BMI=weight/(height**2)

if BMI<19:
    print("underweight")
if 19<BMI<25:
    print("normalweight")
if BMI>25:
    print("overweight")

num1 =(float(input("num1=")))
num2 =(float(input("num2=")))
operator=(input("chose (+,-,*,/)"))

if operator=="+": 
   result=num1+num2
   print(result)
elif operator=="-":
   result=num1-num2
   print(result)
elif operator=="*":
   result=num1*num2
   print(result)
elif operator=="/":
   result=num1/num2
   print(result)

num1 =(float(input("num1=")))
num2 =(float(input("num2=")))
num3 =(float(input("num3=")))

if num1==num2 or num2==num3 or num3==num1:
    print("შეიყვანე განსხვავებული რიცხვები")
elif num1>num2 and num1>num3:
    print(num1)
elif num2>num1 and num2>num3:
    print(num2)
else:
    print(num3)