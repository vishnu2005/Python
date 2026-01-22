import random as r
n=int(input("enter no.of flips:"))
head=0
tail=0
#base case
if n<0:
    print("enter a correct number")
for i in range(0,n):
    if(r.random()<0.5):
        head+=1
    else:
        tail+=1
percent=float (head/n) * 100
print(f"Percentage:{percent}")
