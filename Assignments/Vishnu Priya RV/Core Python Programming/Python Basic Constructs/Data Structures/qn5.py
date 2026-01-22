inp={"timeout": 10}, {"timeout": 20, "debug": True}  #In Python, a comma creates a tuple. Parentheses are optional when creating a tuple.
ans=dict()
for i in inp:
    for key,value in i.items():
        ans[key]=value
        
print(ans)