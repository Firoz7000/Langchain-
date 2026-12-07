from pydantic import BaseModel

class Student(BaseModel):
    name: str 
    age: int
    grade: str
new_student = Student(name='Firoz', age=20, grade='A')

student = Student(**new_student.model_dump())

print(student.name)
print(student.age)
print(student.grade)