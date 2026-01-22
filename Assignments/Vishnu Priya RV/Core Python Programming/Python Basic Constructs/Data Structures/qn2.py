products=list(input("enter a list of products with space separated:").split())
price=list(map(int,input("enter a list of price with space separated:").split()))
dictn=zip(products,price)
print(list(dictn))