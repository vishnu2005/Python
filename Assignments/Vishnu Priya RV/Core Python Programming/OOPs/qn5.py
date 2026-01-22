class Product:
    def __init__(self,name,stock,price):
        self.name=name
        self.stock=stock
        self.price=price
    def add_stock(self):
        self.stock+=1
    def sell(self,qty):
        self.stock-=qty

p = Product("Laptop", 5 , 100000) 
p.sell(2) 
print(p.stock)