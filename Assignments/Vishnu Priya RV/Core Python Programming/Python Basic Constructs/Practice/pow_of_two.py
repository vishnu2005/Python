import math as m
n=int(input("enter a number:"))
if(n<0 | n>31):
    print("enter a correct number")
for i in range(1,31):
    if(m.pow(2,i)<m.pow(2,n)):
        print(m.pow(2,i))
