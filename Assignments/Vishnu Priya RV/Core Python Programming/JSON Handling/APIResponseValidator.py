import json

def validate_response(res):
    try:
        data=json.loads(res)
        v1=data["status"]
        v2=data["data"]
        v3=data["message"]
        return True

    except KeyError:
        return False
    except json.JSONDecodeError:
        return "Can't Parse the JSON string"

response = '{"status": 200, "data": {"user": "Alex"}, "message":"Success"}'
print(validate_response(response))