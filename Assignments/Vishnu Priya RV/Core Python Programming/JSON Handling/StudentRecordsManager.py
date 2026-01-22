import json

def save_student(student_dict):
    s=json.dumps(student_dict)
    f=open("students.json",'w')
    f.write(s)

def load_students():
    try:
        f=open("students.json",'r')
        x=json.load(f)
        return x
    except FileNotFoundError:
        return "File not found!"

students = [
{"name": "Riya", "grade": "A", "age": 20},
{"name": "John", "grade": "B", "age": 21}
]
save_student(students)
print(load_students())
