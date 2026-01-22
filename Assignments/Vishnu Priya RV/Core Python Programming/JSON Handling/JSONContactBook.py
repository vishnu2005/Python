import json
contact = {"name": "Alex", "phone": "123-456-7890", "email":
"alex@example.com"}
data=json.dumps(contact,indent=3)
print(data)
