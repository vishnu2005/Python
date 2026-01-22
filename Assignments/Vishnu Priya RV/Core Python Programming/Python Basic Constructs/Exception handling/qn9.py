def value_error_handler(value):
    return f"Handled ValueError: {value}"

def type_error_handler(value):
    return f"Handled TypeError: {value}"

def handle_error(error_type, value):
    handlers = {
        "ValueError": value_error_handler,
        "TypeError": type_error_handler
    }
    try:
        handler = handlers[error_type]
        result = handler(value)
        return result
    except KeyError:
        return "Unknown"
    finally:
        print("Error logged")

output = handle_error("ValueError", "bad")
print(output)