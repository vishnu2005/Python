import json
def update_inventory(key,val):
    with open("inventory.json",'r') as f:
        inv=json.load(f)
    inv[key]=val
    with open("inventory.json",'w') as f:
        json.dump(inv,f,indent=4)
    print(inv)

update_inventory("Laptop", 15)