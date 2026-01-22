class Employee:
    count=0
    def __init__(self,name):
        self.name=name
        Employee.count+=1
    
e1=Employee("alex")
e2=Employee("riya")
e3=Employee("bob")
print(Employee.count)
