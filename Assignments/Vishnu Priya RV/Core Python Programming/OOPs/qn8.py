class ExpenseTracker:
    def __init__(self):
        self.expense=[]

    def add_expense(self,x):
        self.expense.append(x)

    def total_expense(self):
        total=0
        for i in self.expense:
            total+=i
        return total
    
e = ExpenseTracker() 
e.add_expense(200) 
e.add_expense(300)
print(e.total_expense())
