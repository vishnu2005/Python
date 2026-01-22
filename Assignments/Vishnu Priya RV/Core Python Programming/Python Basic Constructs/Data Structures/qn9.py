
def serializer(inp):
    ans=list()
    for i in inp:
        res=dict()
        key,value=i
        res['name']=key
        res['department']=value
        ans.append(res)
    print(ans)

inp=[("Alex", "IT"), ("Riya", "HR")]
serializer(inp)
