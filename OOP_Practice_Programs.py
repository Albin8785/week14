# # #1
# # class Car:
# #     def __init__(self, brand, color):
# #         self.brand = brand
# #         self.color = color

# #     def show_details(self):
# #         print(f"Brand: {self.brand}, Color: {self.color}")

# # c1 = Car("Toyota", "Red")
# # c1.show_details()


# # #2
# # class Student:
# #     def __init__(self, name, marks):
# #         self.name = name
# #         self.marks = marks

# #     def display(self):
# #         print(f"Student Name: {self.name}, Marks: {self.marks}")

# # s1 = Student("Albin", 88)
# # s1.display()


# # #3
# # class Employee:
# #     company = "Infyweb"

# #     def __init__(self, name):
# #         self.name = name

# # e1 = Employee("Albin")
# # e2 = Employee("Joseph")

# # print(f"Name: {e1.name}, Company: {Employee.company}")
# # print(f"Name: {e2.name}, Company: {Employee.company}")


# # #4
# # class BankAccount:
# #     def __init__(self, balance):
# #         self.__balance = balance  # Private variable

# #     def deposit(self, amount):
# #         self.__balance += amount

# #     def withdraw(self, amount):
# #         if amount <= self.__balance:
# #             self.__balance -= amount
# #         else:
# #             print("Insufficient balance!")

# #     def get_balance(self):
# #         print("Current Balance:", self.__balance)

# # acc = BankAccount(1000)
# # acc.deposit(500)
# # acc.withdraw(300)
# # acc.get_balance()


# # #5
# # class Rectangle:
# #     def __init__(self, length, width):
# #         self.length = length
# #         self.width = width

# #     def area(self):
# #         return self.length * self.width

# #     def compare_area(self, other):
# #         if self.area() > other.area():
# #             print("First rectangle is larger.")
# #         elif self.area() < other.area():
# #             print("Second rectangle is larger.")
# #         else:
# #             print("Both rectangles are equal.")

# # r1 = Rectangle(4, 5)
# # r2 = Rectangle(3, 8)
# # r1.compare_area(r2)


# # #6
# # class Animal:
# #     def sound(self):
# #         pass

# # class Dog(Animal):
# #     def sound(self):
# #         print("Dog barks")

# # class Cat(Animal):
# #     def sound(self):
# #         print("Cat meows")

# # animals = [Dog(), Cat()]
# # for a in animals:
# #     a.sound()



# # #7
# # import math

# # class Circle:
# #     @staticmethod
# #     def area_of_circle(r):
# #         return math.pi * r * r

# # radius = 5
# # print("Area of Circle:", Circle.area_of_circle(radius))


# # #8
# from abc import ABC, abstractmethod

# # class Shape(ABC):
# #     @abstractmethod
# #     def area(self):
# #         pass

# # class Rectangle(Shape):
# #     def __init__(self, length, width):
# #         self.length = length
# #         self.width = width

# #     def area(self):
# #         return self.length * self.width

# # class Circle(Shape):
# #     def __init__(self, radius):
# #         self.radius = radius

# #     def area(self):
# #         return math.pi * self.radius ** 2


# # l = float(input("Enter rectangle length: "))
# # w = float(input("Enter rectangle width: "))
# # r = float(input("Enter circle radius: "))
# # rect = Rectangle(l, w)
# # circ = Circle(r)
# # print("Rectangle Area:", rect.area())
# # print("Circle Area:", circ.area())


# # #9
# # class Student:
# #     def __init__(self, name, roll_no, marks):
# #         self.name = name
# #         self.roll_no = roll_no
# #         self.marks = marks

# #     def display(self):
# #         print(f"Name: {self.name}, Roll No: {self.roll_no}, Marks: {self.marks}")

# #     def grade(self):
# #         if self.marks >= 90:
# #             print("Grade: A")
# #         elif self.marks >= 75:
# #             print("Grade: B")
# #         else:
# #             print("Grade: C")

# #     def update_marks(self, new_marks):
# #         self.marks = new_marks
# #         print(f"Marks updated for {self.name} to {self.marks}")

# # s1 = Student("Albin", 101, 92)
# # s2 = Student("Chris", 102, 78)
# # s3 = Student("Joseph", 103, 65)

# # s1.display()
# # s2.display()
# # s3.display()
# # s2.update_marks(85)
# # s2.grade()


# # #10
# # class Vehicle(ABC):
# #     @abstractmethod
# #     def show_info(self):
# #         pass

# # class Car(Vehicle):
# #     def __init__(self, brand, price):
# #         self.brand = brand
# #         self.__price = price  # Encapsulated

# #     def show_info(self):
# #         print(f"Car Brand: {self.brand}, Price: ₹{self.__price}")

# # class ElectricCar(Car):
# #     def __init__(self, brand, price, battery_range):
# #         super().__init__(brand, price)
# #         self.battery_range = battery_range

# #     def show_info(self):
# #         print(f"Electric Car: {self.brand}, Range: {self.battery_range} km")

# # v1 = Car("Toyota", 1000000)
# # v2 = ElectricCar("Tesla", 5000000, 600)

# # for v in [v1, v2]:
# #     v.show_info()
