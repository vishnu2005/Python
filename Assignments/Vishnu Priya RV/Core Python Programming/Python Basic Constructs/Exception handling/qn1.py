bonus=int(input("enter the bonus amount:"))
count=int(input("enter employee count:"))

try:
    ans=bonus/count
    print(ans)
except ZeroDivisionError:
    print("0.0")
    print("Employee count can't be zero!")
finally:
    print("Bye")