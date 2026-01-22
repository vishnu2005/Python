def get_age(age):
    age=int(age)
    return age

age=input("enter age:")
try:
    ans=get_age(age)
    print(ans)
except ValueError:
    print(-1)
