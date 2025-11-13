def add(x,y):
    return x + y
def sub(x,y):
    return x - y
def mul(x,y):
    return x * y
def div(x,y):
    return x / y
print("plese select the operation: ")
print("a. Add")
print("b. subtract")
print("c. multiply")
print("d. divide")
choice = input("plese enter your choice(A or B or C or D): ")
num1 = int(input("plese enter the first number: "))
num2 = int(input("plese enter the second number: "))
if choice == ("a"or"A"):
    print(num1," + ",num2," = ",add(num1,num2))
elif choice == ("b"or"B"):
    print(num1," - ",num2," = ",sub(num1,num2))
elif choice == ("c"or"C"):
    print(num1," * ",num2," = ",mul(num1,num2))
elif choice == ("d"or"D"):
    print(num1," / ",num2," = ",div(num1,num2))
else:
    print("enter valid inputs")
