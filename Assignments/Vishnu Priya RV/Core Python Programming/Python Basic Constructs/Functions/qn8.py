
def invoke(command_name, commands_dict):
    
    if command_name not in commands_dict:
        raise ValueError(f"Unknown command: {command_name}")

    
    func = commands_dict[command_name]

    
    result = func()
    return result

res=invoke("start", {"start": lambda: "System started"})
print(res)
