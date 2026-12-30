operator=input("Enter the operator(+ - * /): ")
num1=int(input("Enter first number:"))
num2=int(input("Enter second number:"))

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
else:
    print(f"{operator} is not a valid operator")