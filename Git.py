# class Student:
#     count = 0
#     def __init__(self,name,marks):
#         self.name=name
#         self.marks=marks
#         Student.count+=1
        
#     def ini(self):
#         print(f"Student : {self.name} scored {self.marks}")
        
#     @classmethod
#     def clss(cls):
#         print(f"total students are: {cls.count}")
        
# s1 = Student("rahul", 85)
# s2 = Student("anil", 90)
# s3 = Student("hegna", 69)


# s1.ini()
# s2.ini()
# s3.ini()
# Student.clss()




# class Bankaccount:

#     def __init__(self, acc, bal):
#         self.acc = acc
#         self.bal = bal

#     def deposit(self, amount):
#         self.bal = self.bal + amount

#     def withdraw(self, amount):
#         self.bal = self.bal - amount

#     def display_balance(self):
#         print(f"Account holder: {self.acc}")
#         print(f"Balance: {self.bal}")


# a1 = Bankaccount("Rahul", 1000)

# a1.deposit(500)
# a1.withdraw(200)
# a1.display_balance()
