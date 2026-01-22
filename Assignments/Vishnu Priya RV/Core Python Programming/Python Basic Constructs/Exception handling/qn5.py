a=input("enter a:")
b=input("enter b:")

try:
    a=int(a)
    b=int(b)
    ans=a/b
except ZeroDivisionError:
    print("Can't divide by zero!")
except ValueError:
    print("Invalid value entered")