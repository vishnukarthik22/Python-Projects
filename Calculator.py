def calculate(n1,n2,opr):
    if opr=='+':
        return (n1+n2)
    elif opr=='-':
        return (n1-n2)
    elif opr=='/':
        return (n1/n2)
    elif opr=='%':
        return (n1%n2)
    else:
        print("Invalid operator")
        return 0
num1=int(input("Enter ur 1st number: "))
num2=int(input("Enter ur 2nd number: "))
op=input("Enter operator: ")
result=calculate(num1,num2,op)
print(f"result: {result}")