def read_config(filename):
    f=open(f"{filename}")
    print(f.read())

filename=input("enter the filename:")
try:
    read_config(filename)
except FileNotFoundError:
    print("Not Found")
finally:
    print("Check Done")