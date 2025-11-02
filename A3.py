def add(a,b):
    return a + b

def sub(a , b):
    return a-b

def multipy(a,b):
    return a*b

def divide(a,b):
    return a/b
print("welcome to the calculator")
print("Please select any operation -\n")
print("1. Add")
print("2. Substract")
print("3. Multiply")
print("4. Divide")
print("5. Exit")

ch=input("please enter your choice: ")

if ch=="1":
    print("Addition")
    a=int(input("Enter the value: "))
    b=int(input("Enter second value: "))
    result=a+b
    print("The sum of",a, "and", b, "is: ",result)

elif ch=="2":
    print("Substractiom")
    a=int(input("Enter the value: "))
    b=int(input("Enter second value: "))
    result=a-b
    print("The reminder of",a, "and", b, "is: ",result)

elif ch=="3":
    print("Multiplication")
    a=int(input("Enter the value: "))
    b=int(input("Enter second value: "))
    result=a*b
    print("The  product of",a, "and", b ,"is: ",result)

elif ch=="4":
    print("Divition")
    a=int(input("Enter the value: "))
    b=int(input("Enter second value: "))
    result=a/b
    print("The reminder of",a, "and", b, "is: ",result)
