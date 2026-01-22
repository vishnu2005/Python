num=int(input("enter num:"))
den=int(input("enter den:"))

try:
    ans=num/den
except ZeroDivisionError:
    print(0)
else:
    print("Success:",ans)
finally:
    print("Log closed")