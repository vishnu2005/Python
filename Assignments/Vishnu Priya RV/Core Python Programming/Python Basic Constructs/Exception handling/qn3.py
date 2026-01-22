def get_item(ls,n):
    return ls[n]

ls=list(map(int,input("enter the list of elements separated by space:").split()))
ind=int(input("enter the index:"))

try:
    ans=get_item(ls,ind)
    print(ans)
except IndexError:
    print(None)