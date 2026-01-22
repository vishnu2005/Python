class InvalidAgeError(Exception):
    pass

def validate_age(age):
    if(age<18 or age>100):
        raise InvalidAgeError("Invalid age entered")
    else:
        print("Valid")

age=int(input("enter age:"))
try:
    validate_age(age)
except InvalidAgeError:
    print("InvalidAgeError occurred")
    