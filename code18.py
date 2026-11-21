# a =  67
# b =  89
# print(a + b)

class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):
      return f"Student : {self.name} , Age : {self.age} " 
     
s = Student("Rahul", 20)
print(s)