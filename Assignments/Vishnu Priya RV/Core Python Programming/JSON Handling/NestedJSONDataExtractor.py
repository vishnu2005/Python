import json
def get_nested_value(json_data, key_path):
    val=0
    for i in key_path:
        
            k=json_data[i]
            json_data=k
    return k
data = {"company": {"department": {"employees": [{"name": "Riya", "id":101}]}}}
print(get_nested_value(data, ["company", "department", "employees", 0,"name"]))