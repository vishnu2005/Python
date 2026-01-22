def calculate_net_salary(gross,tax_rate):
    tax_rate=tax_rate/100
    minus=tax_rate*gross
    return gross-minus

gross=int(input("enter the gross salary:"))
tax_rate=int(input("enter the tax rate:"))
print(calculate_net_salary(gross,tax_rate))