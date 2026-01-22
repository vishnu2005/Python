
def salesAggregator(ip):
    ans=dict()
    for i in ip:
        key,value=i
        if key in ans:
            ans[key]+=value
        else:
            ans[key]=value
    return ans

res=dict()
inp=[("Electronics", 1000), ("Furniture", 2000), ("Electronics", 1500)]
res=salesAggregator(inp)
print(res)
