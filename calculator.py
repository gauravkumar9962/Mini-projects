x = int(input("Enter first number :"))
op = input("Enter operator :")
y = int(input("Enter secon number :"))

if(op=='+'):
    print(f"The sum of {x} and {y} is :",x + y)
elif(op=='-'):
    print(f"The subtraction of {x} and {y} is :",x - y)
elif(op=='*'):
    print(f"The multiplication of {x} and {y} is :",x * y)
elif(op=='/'):
    print(f"The division of {x} and {y} is :",x / y)
else:
    print("The enter value is incorrcet")