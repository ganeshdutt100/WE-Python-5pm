class Student:
 
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)

student1 = Student("Rahul", 22)
student2 = Student("Amit", 24)
student3 = Student("A", 14)


student1.display()
student2.display()
student3.display()
