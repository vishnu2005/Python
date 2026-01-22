inp=int(input("enter the no.of data:"))
cust=[]
for i in range(0,inp):
    elt=input(f"enter {i+1}th entry:")
    cust.append(elt)

ans=[]

for i in cust:
    if(i=="" or i==None or i==" "):
        pass
    else:
        ans.append(i)
print(ans)

