n=int(input("enter a number:"))
ans=0.0
if(n==0):
    print("enter correctly")
else:
    for i in range(1,n+1):
        ans+= float(1/i)
print(ans)