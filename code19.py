# class Employee:   
#  def __init__(self, name, salary):     
#        self.name = name     
#        self._salary = salary
# 
# emp = Employee("Rahul", 50000)
# print(emp.name)
# print(emp._salary)



# class BankAccount:
# 
#     def __init__(self, balance):
#         self.__balance = balance
# 
#     def show_balance(self):
#         print(self.__balance)
# 
# 
# account = BankAccount(50000)
# # print(account.__balance)
# 
# account.show_balance()



class Student:

    def __init__(self, name, age):
        self.name = name
        self.__age = age

    def get_age(self):
        return self.__age
# 
    def set_age(self, age):

        if age > 0:
            self.__age = age
        else:
            print("Invalid age")


s1 = Student("Rahul", 22)

print(s1.get_age())
# print(s1.__age)


s1.set_age(25)
# 
print(s1.get_age())