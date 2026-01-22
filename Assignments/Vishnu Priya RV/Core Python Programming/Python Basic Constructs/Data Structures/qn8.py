from collections import Counter

def top_n_words(inp,n):
    cc=Counter(inp)
    res=dict(cc) 
    ans=dict(list(res.items())[:n]) # to slice a dictionary : first convert to tuple (key,value) of list and then slice the list then convert it back to dictionary
    print(ans)
review=list(input("enter the customer reviews:").split())
n=int(input("enter the value for 'n':"))
top_n_words(review,n)

