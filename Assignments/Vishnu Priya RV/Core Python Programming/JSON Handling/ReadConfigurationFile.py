import json

f=open("config.json",'r')
json_data=f.read()
print(json.loads(json_data)['app_name'])